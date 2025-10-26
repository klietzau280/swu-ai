#!/usr/bin/env python3
"""
Fetch decklist URLs from SWU Competitive Hub

Extracts melee.gg decklist URLs from https://www.swu-competitivehub.com/decklists/
to feed into the decklist scraper.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Dict

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Error: Required packages not installed.")
    print("Install with: pip install requests beautifulsoup4")
    sys.exit(1)


class CompetitiveHubFetcher:
    """Fetches decklist URLs from the SWU Competitive Hub."""

    def __init__(self):
        self.base_url = "https://www.swu-competitivehub.com"
        self.decklists_url = f"{self.base_url}/decklists/"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def fetch_decklist_urls(self, max_pages: int = 5) -> List[Dict]:
        """
        Fetch decklist URLs from the competitive hub.

        Args:
            max_pages: Maximum number of pages to scrape

        Returns:
            List of dictionaries containing URL and metadata
        """
        decklists = []

        for page in range(1, max_pages + 1):
            print(f"Fetching page {page}...")

            try:
                # Try to fetch the page
                url = self.decklists_url if page == 1 else f"{self.decklists_url}?page={page}"
                response = self.session.get(url, timeout=10)
                response.raise_for_status()

                soup = BeautifulSoup(response.content, 'html.parser')

                # Find all decklist links
                page_decklists = self._extract_decklists_from_page(soup)

                if not page_decklists:
                    print(f"  No decklists found on page {page}")
                    break

                decklists.extend(page_decklists)
                print(f"  Found {len(page_decklists)} decklists")

            except Exception as e:
                print(f"  Error fetching page {page}: {e}")
                break

        return decklists

    def _extract_decklists_from_page(self, soup: BeautifulSoup) -> List[Dict]:
        """Extract decklist information from a competitive hub page."""
        decklists = []

        # Look for links to melee.gg decklists
        melee_links = soup.find_all('a', href=re.compile(r'melee\.gg/Decklist/View', re.I))

        for link in melee_links:
            href = link.get('href')

            # Ensure full URL
            if not href.startswith('http'):
                continue

            decklist_info = {
                'url': href,
                'metadata': self._extract_link_metadata(link)
            }

            decklists.append(decklist_info)

        # Also look for any tournament result tables
        tournament_tables = soup.find_all('table', class_=re.compile(r'tournament|results|decklist', re.I))
        for table in tournament_tables:
            table_decklists = self._extract_from_table(table)
            decklists.extend(table_decklists)

        # Remove duplicates
        seen_urls = set()
        unique_decklists = []
        for d in decklists:
            if d['url'] not in seen_urls:
                seen_urls.add(d['url'])
                unique_decklists.append(d)

        return unique_decklists

    def _extract_link_metadata(self, link_element) -> Dict:
        """Extract metadata from the link or its parent elements."""
        metadata = {
            'tournament': None,
            'player': None,
            'placement': None,
            'archetype': None,
            'date': None
        }

        # Get link text
        link_text = link_element.get_text(strip=True)
        metadata['link_text'] = link_text

        # Look at parent rows/divs for context
        parent_row = link_element.find_parent(['tr', 'div', 'article'])
        if parent_row:
            row_text = parent_row.get_text()

            # Try to find player name
            player_match = re.search(r'Player:\s*([^|]+)', row_text, re.I)
            if player_match:
                metadata['player'] = player_match.group(1).strip()

            # Try to find placement
            placement_match = re.search(r'(1st|2nd|3rd|\dth|\d+th Place|Top \d+)', row_text, re.I)
            if placement_match:
                metadata['placement'] = placement_match.group(1)

            # Try to find tournament name
            tournament_elem = parent_row.find_previous(string=re.compile(r'Tournament|Event', re.I))
            if tournament_elem:
                metadata['tournament'] = tournament_elem.strip()

            # Try to find date
            date_match = re.search(r'(\d{1,2}/\d{1,2}/\d{4}|\d{4}-\d{2}-\d{2})', row_text)
            if date_match:
                metadata['date'] = date_match.group(1)

        return metadata

    def _extract_from_table(self, table) -> List[Dict]:
        """Extract decklists from a tournament results table."""
        decklists = []

        rows = table.find_all('tr')
        for row in rows:
            # Find melee.gg links in this row
            link = row.find('a', href=re.compile(r'melee\.gg/Decklist/View', re.I))
            if not link:
                continue

            href = link.get('href')
            if not href.startswith('http'):
                continue

            # Extract data from row cells
            cells = row.find_all(['td', 'th'])
            cell_texts = [cell.get_text(strip=True) for cell in cells]

            decklist_info = {
                'url': href,
                'metadata': {
                    'row_data': cell_texts,
                    'link_text': link.get_text(strip=True)
                }
            }

            # Try to parse common table structures
            if len(cell_texts) >= 2:
                # Common format: [Placement, Player, Deck, Link]
                placement_match = re.match(r'(\d+|1st|2nd|3rd)', cell_texts[0], re.I)
                if placement_match:
                    decklist_info['metadata']['placement'] = cell_texts[0]
                    if len(cell_texts) > 1:
                        decklist_info['metadata']['player'] = cell_texts[1]
                    if len(cell_texts) > 2:
                        decklist_info['metadata']['archetype'] = cell_texts[2]

            decklists.append(decklist_info)

        return decklists

    def save_urls(self, decklists: List[Dict], output_file: str = "data/raw/tournaments/decklist_urls.json"):
        """Save the fetched URLs to a JSON file."""
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            'fetched_at': datetime.now().isoformat(),
            'source': self.decklists_url,
            'total_urls': len(decklists),
            'decklists': decklists
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"\n✓ Saved {len(decklists)} decklist URLs to {output_path}")
        return output_path


def main():
    """Main entry point."""
    fetcher = CompetitiveHubFetcher()

    print("Fetching decklist URLs from SWU Competitive Hub...")
    print(f"Source: {fetcher.decklists_url}\n")

    decklists = fetcher.fetch_decklist_urls(max_pages=5)

    if decklists:
        output_path = fetcher.save_urls(decklists)

        # Print summary
        print(f"\n{'='*60}")
        print(f"SUMMARY")
        print(f"{'='*60}")
        print(f"Total decklist URLs found: {len(decklists)}")

        # Show sample URLs
        print(f"\nSample URLs:")
        for d in decklists[:5]:
            print(f"  - {d['url']}")
            if d['metadata'].get('player'):
                print(f"    Player: {d['metadata']['player']}")
            if d['metadata'].get('placement'):
                print(f"    Placement: {d['metadata']['placement']}")

        print(f"\nNext step: Run scrape_decklists.py using these URLs")
    else:
        print("\n✗ No decklist URLs found. The website structure may have changed.")


if __name__ == '__main__':
    main()
