#!/usr/bin/env python3
"""
Star Wars Unlimited Tournament Decklist Scraper

Scrapes tournament decklists from melee.gg to build a dataset of competitive decks
for AI deck building analysis.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Error: Required packages not installed.")
    print("Install with: pip install requests beautifulsoup4")
    sys.exit(1)


class MeleeGGScraper:
    """Scraper for melee.gg Star Wars Unlimited tournament decklists."""

    def __init__(self, output_dir: str = "data/raw/tournaments"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def scrape_decklist(self, url: str) -> Optional[Dict]:
        """
        Scrape a single decklist from melee.gg.

        Args:
            url: Full URL to the decklist (e.g., https://melee.gg/Decklist/View/UUID)

        Returns:
            Dictionary with decklist data or None if failed
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')

            decklist = {
                'url': url,
                'scraped_at': datetime.now().isoformat(),
                'tournament': self._extract_tournament_info(soup),
                'player': self._extract_player_name(soup),
                'placement': self._extract_placement(soup),
                'leader': None,
                'base': None,
                'cards': [],
                'deck_size': 0,
                'curve': {},
                'aspects': [],
                'aspect_penalties': 0
            }

            # Extract deck contents
            self._extract_deck_cards(soup, decklist)

            # Calculate statistics
            self._calculate_statistics(decklist)

            return decklist

        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return None

    def _extract_tournament_info(self, soup: BeautifulSoup) -> Dict:
        """Extract tournament name, date, and location."""
        tournament = {
            'name': None,
            'date': None,
            'location': None,
            'level': None
        }

        # Look for tournament info in various locations
        tournament_header = soup.find('h1', class_=re.compile(r'tournament|event', re.I))
        if tournament_header:
            tournament['name'] = tournament_header.get_text(strip=True)

        # Try to find tournament link or metadata
        tournament_link = soup.find('a', href=re.compile(r'/Tournament/View'))
        if tournament_link:
            tournament['name'] = tournament_link.get_text(strip=True)

        # Look for date
        date_elem = soup.find(string=re.compile(r'\d{1,2}/\d{1,2}/\d{4}'))
        if date_elem:
            tournament['date'] = date_elem.strip()

        return tournament

    def _extract_player_name(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract player name from decklist page."""
        # Look for player name in various locations
        player_elem = soup.find('span', class_=re.compile(r'player|owner', re.I))
        if player_elem:
            return player_elem.get_text(strip=True)

        # Try metadata
        player_meta = soup.find('meta', property='og:title')
        if player_meta and player_meta.get('content'):
            # Often format is "Player Name - Deck Name"
            content = player_meta['content']
            if '-' in content:
                return content.split('-')[0].strip()

        return "Unknown"

    def _extract_placement(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract tournament placement (1st, 2nd, Top 8, etc.)."""
        # Look for placement indicators
        placement_elem = soup.find(string=re.compile(r'(1st|2nd|3rd|\dth) Place|Top \d+', re.I))
        if placement_elem:
            return placement_elem.strip()

        # Check for rank/standing
        rank_elem = soup.find('span', class_=re.compile(r'rank|standing|place', re.I))
        if rank_elem:
            return rank_elem.get_text(strip=True)

        return None

    def _extract_deck_cards(self, soup: BeautifulSoup, decklist: Dict):
        """Extract all cards from the decklist."""

        # Find leader section
        leader_section = soup.find(string=re.compile(r'Leader', re.I))
        if leader_section:
            leader_card = self._find_next_card(leader_section)
            if leader_card:
                decklist['leader'] = leader_card

        # Find base section
        base_section = soup.find(string=re.compile(r'Base', re.I))
        if base_section:
            base_card = self._find_next_card(base_section)
            if base_card:
                decklist['base'] = base_card

        # Find deck cards (usually in a table or list)
        card_rows = soup.find_all('tr', class_=re.compile(r'card|deck-card', re.I))
        if not card_rows:
            # Try finding divs with card data
            card_rows = soup.find_all('div', class_=re.compile(r'card-row|deck-card', re.I))

        for row in card_rows:
            card = self._parse_card_row(row)
            if card:
                decklist['cards'].append(card)

        # If we didn't find structured data, try plain text parsing
        if not decklist['cards']:
            self._extract_cards_from_text(soup, decklist)

    def _find_next_card(self, text_element) -> Optional[Dict]:
        """Find the next card element after a text element."""
        parent = text_element.parent
        if not parent:
            return None

        # Look for siblings or nearby elements with card data
        next_elem = parent.find_next_sibling()
        if next_elem:
            card_text = next_elem.get_text(strip=True)
            return self._parse_card_text(card_text)

        return None

    def _parse_card_row(self, row_element) -> Optional[Dict]:
        """Parse a card from a table row or div."""
        text = row_element.get_text(strip=True)
        return self._parse_card_text(text)

    def _parse_card_text(self, text: str) -> Optional[Dict]:
        """
        Parse card information from text.
        Expected format: "3x Card Name (SET)" or "Card Name (SET) x3"
        """
        if not text:
            return None

        # Pattern: count x card_name (set_code)
        pattern1 = r'^(\d+)x?\s+(.+?)\s*\(([A-Z]{3})\)(?:\s*#(\d+))?'
        match = re.match(pattern1, text, re.I)

        if match:
            count = int(match.group(1))
            name = match.group(2).strip()
            set_code = match.group(3).upper()
            number = match.group(4) if match.group(4) else None

            return {
                'name': name,
                'count': count,
                'set': set_code,
                'number': number
            }

        # Pattern: card_name (set_code) x count
        pattern2 = r'^(.+?)\s*\(([A-Z]{3})\)(?:\s*#(\d+))?\s*x?(\d+)?'
        match = re.match(pattern2, text, re.I)

        if match:
            name = match.group(1).strip()
            set_code = match.group(2).upper()
            number = match.group(3) if match.group(3) else None
            count = int(match.group(4)) if match.group(4) else 1

            return {
                'name': name,
                'count': count,
                'set': set_code,
                'number': number
            }

        return None

    def _extract_cards_from_text(self, soup: BeautifulSoup, decklist: Dict):
        """Fallback: extract cards from plain text content."""
        # Find the main deck content area
        deck_text = soup.get_text()
        lines = deck_text.split('\n')

        for line in lines:
            line = line.strip()
            if not line:
                continue

            card = self._parse_card_text(line)
            if card:
                decklist['cards'].append(card)

    def _calculate_statistics(self, decklist: Dict):
        """Calculate deck statistics like curve, aspects, etc."""
        decklist['deck_size'] = sum(card['count'] for card in decklist['cards'])

        # Calculate mana curve (would need card database for costs)
        # This is a placeholder - will be enhanced with card data lookup
        decklist['curve'] = {
            '0': 0, '1': 0, '2': 0, '3': 0, '4': 0,
            '5': 0, '6': 0, '7+': 0
        }

        # Aspect analysis would also need card database
        # Placeholder for now
        decklist['aspects'] = []
        decklist['aspect_penalties'] = 0

    def scrape_multiple(self, urls: List[str]) -> List[Dict]:
        """Scrape multiple decklists."""
        results = []

        for i, url in enumerate(urls, 1):
            print(f"Scraping {i}/{len(urls)}: {url}")
            decklist = self.scrape_decklist(url)

            if decklist:
                results.append(decklist)
                print(f"  ✓ Success: {decklist.get('deck_size', 0)} cards")
            else:
                print(f"  ✗ Failed")

        return results

    def save_results(self, results: List[Dict], filename: str = None):
        """Save scraped results to JSON file."""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"tournament_decks_{timestamp}.json"

        output_path = self.output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        print(f"\n✓ Saved {len(results)} decklists to {output_path}")
        return output_path


def main():
    """Main entry point for scraper."""

    # Sample URLs from the competitive hub
    # These would be collected from https://www.swu-competitivehub.com/decklists/
    sample_urls = [
        # Add actual melee.gg URLs here
        # "https://melee.gg/Decklist/View/ac7ca586-bc64-4488-b9f2-b38100403e47",
    ]

    if not sample_urls:
        print("No URLs provided. Add melee.gg decklist URLs to the sample_urls list.")
        print("\nUsage:")
        print("  1. Edit this script and add URLs to sample_urls")
        print("  2. Or modify to accept URLs via command line arguments")
        return

    scraper = MeleeGGScraper()
    results = scraper.scrape_multiple(sample_urls)

    if results:
        scraper.save_results(results)

        # Print summary
        print(f"\n{'='*60}")
        print(f"SUMMARY")
        print(f"{'='*60}")
        print(f"Total decklists scraped: {len(results)}")
        print(f"Average deck size: {sum(d['deck_size'] for d in results) / len(results):.1f}")

        leaders = [d['leader']['name'] for d in results if d.get('leader')]
        if leaders:
            print(f"\nMost common leaders:")
            from collections import Counter
            for leader, count in Counter(leaders).most_common(5):
                print(f"  - {leader}: {count}")


if __name__ == '__main__':
    main()
