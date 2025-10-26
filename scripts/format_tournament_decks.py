#!/usr/bin/env python3
"""
Format tournament decklists from JSON into clean markdown files.

Creates individual markdown files for each decklist in context/meta/decks/
Uses card database to correctly identify leaders and bases.
"""

import json
import re
from pathlib import Path
from collections import defaultdict


def load_card_database() -> dict:
    """Load the card database for leader/base lookup."""
    db_path = Path('data/raw/card_database.json')

    if not db_path.exists():
        print("Error: Card database not found. Run build_card_database.py first.")
        return {'leaders': {}, 'bases': {}, 'units': {}}

    with open(db_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def normalize_card_name(name: str) -> str:
    """Normalize card name for matching."""
    name = name.replace('&#39;', "'")
    name = name.replace('&#206;', 'Î')
    name = name.replace('&amp;', '&')
    name = ' '.join(name.split())
    return name.strip()


def identify_card_type(card_name: str, card_db: dict) -> str:
    """Identify if a card is a leader, base, or unit."""
    normalized = normalize_card_name(card_name)

    # Try exact match first
    if normalized in card_db['leaders']:
        return 'leader'
    if normalized in card_db['bases']:
        return 'base'
    if normalized in card_db['units']:
        return 'unit'

    # Try partial match (for "| CardName" format from scraper)
    clean_name = normalized.lstrip('| ').strip()

    if clean_name in card_db['leaders']:
        return 'leader'
    if clean_name in card_db['bases']:
        return 'base'
    if clean_name in card_db['units']:
        return 'unit'

    # Check if it contains a leader/base name
    for leader_name in card_db['leaders']:
        if leader_name in normalized or normalized in leader_name:
            return 'leader'

    for base_name in card_db['bases']:
        if base_name in normalized or normalized in base_name:
            return 'base'

    return 'unknown'


def sanitize_filename(name: str) -> str:
    """Convert deck name to safe filename."""
    # Remove special characters, replace spaces with underscores
    name = re.sub(r'[^\w\s-]', '', name)
    name = re.sub(r'\s+', '_', name)
    return name.lower()[:50]  # Limit length


def format_card_name(card_name: str) -> str:
    """Clean up card name formatting."""
    # Handle HTML entities
    card_name = card_name.replace('&#39;', "'")
    card_name = card_name.replace('&#206;', 'Î')
    return card_name.strip()


def group_cards_by_cost(cards: list, card_db: dict) -> dict:
    """Group cards by cost (would need card database for accurate costs)."""
    # For now, group by card type based on name patterns
    grouped = defaultdict(list)

    for card in cards:
        card_name = format_card_name(card['name'])
        count = card['count']

        # Simple heuristic: if name has |, it's likely a unit/leader variant
        if '|' in card_name:
            grouped['units'].append((count, card_name))
        else:
            grouped['events_upgrades'].append((count, card_name))

    return grouped


def create_deck_markdown(deck: dict, output_dir: Path, card_db: dict) -> str:
    """Create markdown file for a single deck."""

    leader = format_card_name(deck['leader'])
    base = format_card_name(deck['base'])
    deck_name = f"{leader} - {base}"

    # Create filename
    filename = sanitize_filename(f"{leader}_{base}")
    output_path = output_dir / f"{filename}.md"

    # Build markdown content
    md_lines = []
    md_lines.append(f"# {deck_name}")
    md_lines.append("")
    md_lines.append(f"**Player**: {deck.get('player', 'Unknown')}")
    md_lines.append(f"**Source**: {deck.get('url', 'Unknown')}")
    md_lines.append(f"**Scraped**: {deck.get('scraped_at', 'Unknown')[:10]}")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # Leader and Base
    md_lines.append("## Leader & Base")
    md_lines.append("")
    md_lines.append(f"- **Leader**: {leader}")
    md_lines.append(f"- **Base**: {base}")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # Filter and deduplicate cards
    all_cards = deck.get('cards', [])
    filtered_cards = []
    seen_names = set()

    for card in all_cards:
        card_name = format_card_name(card['name'])
        card_name_clean = card_name.lstrip('| ').strip()

        # Skip if it's the leader or base
        if card_name_clean == leader or card_name_clean == base:
            continue

        # Skip duplicates (same name, just with/without | prefix)
        if card_name_clean in seen_names:
            continue

        seen_names.add(card_name_clean)

        filtered_cards.append({
            'name': card_name_clean,
            'count': card['count']
        })

    # Calculate actual deck size (excluding leader/base)
    main_deck_size = sum(c['count'] for c in filtered_cards)

    # Separate main deck (up to 50 cards) and sideboard (rest)
    # SWU doesn't have traditional sideboard, but extra cards are listed
    main_deck = []
    running_total = 0

    for card in filtered_cards:
        if running_total + card['count'] <= 50:
            main_deck.append(card)
            running_total += card['count']
        else:
            # If this card would exceed 50, it's probably a counting error
            # Include it anyway
            main_deck.append(card)
            running_total += card['count']

    md_lines.append("## Main Deck")
    md_lines.append("")
    md_lines.append(f"**Total**: {main_deck_size} cards")
    md_lines.append("")

    # Group cards by type
    units = []
    events_upgrades = []

    for card in main_deck:
        if '|' in card['name']:
            units.append((card['count'], card['name']))
        else:
            events_upgrades.append((card['count'], card['name']))

    # Units section
    if units:
        md_lines.append("### Units & Characters")
        md_lines.append("")
        for count, name in sorted(units, key=lambda x: x[1]):
            md_lines.append(f"- {count}x {name}")
        md_lines.append("")

    # Events/Upgrades section
    if events_upgrades:
        md_lines.append("### Events & Upgrades")
        md_lines.append("")
        for count, name in sorted(events_upgrades, key=lambda x: x[1]):
            md_lines.append(f"- {count}x {name}")
        md_lines.append("")

    # Write file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))

    return str(output_path)


def fix_leader_base_from_cards(deck: dict, card_db: dict) -> dict:
    """Fix leader and base identification using card database and card list."""

    # Get all cards from deck
    all_cards = deck.get('cards', [])

    # Find actual leader and base
    found_leader = None
    found_base = None

    for card in all_cards:
        card_name = normalize_card_name(card['name'])
        card_type = identify_card_type(card_name, card_db)

        # Leaders and bases typically have count = 1
        if card['count'] == 1:
            if card_type == 'leader' and not found_leader:
                found_leader = card_name.lstrip('| ').strip()
            elif card_type == 'base' and not found_base:
                found_base = card_name.lstrip('| ').strip()

    # Update deck if we found better matches
    if found_leader:
        deck['leader'] = found_leader
    if found_base:
        deck['base'] = found_base

    return deck


def main():
    """Main entry point."""

    # Load card database
    print("Loading card database...")
    card_db = load_card_database()
    print(f"  Leaders: {len(card_db['leaders'])}, Bases: {len(card_db['bases'])}")

    # Load tournament decks
    json_file = Path('data/raw/tournaments/tournament_decks_20251026_144136.json')

    if not json_file.exists():
        print(f"Error: {json_file} not found")
        print("Run scraper first: ./scripts/scrape_with_curl.sh")
        return

    with open(json_file, 'r', encoding='utf-8') as f:
        decks = json.load(f)

    print(f"Loaded {len(decks)} decklists")

    # Fix leader/base identification
    print("Fixing leader/base identification...")
    for deck in decks:
        deck = fix_leader_base_from_cards(deck, card_db)

    # Create output directory
    output_dir = Path('context/meta/decks')
    output_dir.mkdir(parents=True, exist_ok=True)

    # Process each deck
    created = []
    for i, deck in enumerate(decks, 1):
        try:
            output_path = create_deck_markdown(deck, output_dir, card_db)
            created.append(output_path)

            if i % 20 == 0:
                print(f"  Processed {i}/{len(decks)} decks...")
        except Exception as e:
            print(f"  Error processing deck {i}: {e}")
            continue

    print(f"\n✓ Created {len(created)} markdown files in {output_dir}/")

    # Create index file
    create_index(decks, output_dir)


def create_index(decks: list, output_dir: Path):
    """Create an index file listing all decks."""

    index_path = output_dir.parent / 'tournament-decks-index.md'

    md_lines = []
    md_lines.append("# Tournament Decklists Index")
    md_lines.append("")
    md_lines.append(f"**Total Decks**: {len(decks)}")
    md_lines.append(f"**Source**: melee.gg via SWU Competitive Hub")
    md_lines.append(f"**Last Updated**: 2025-10-26")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # Group by archetype
    archetypes = defaultdict(list)
    for deck in decks:
        leader = format_card_name(deck['leader'])
        base = format_card_name(deck['base'])
        archetype = f"{leader} / {base}"
        archetypes[archetype].append(deck)

    md_lines.append(f"## Archetypes ({len(archetypes)} unique)")
    md_lines.append("")

    for archetype, deck_list in sorted(archetypes.items(), key=lambda x: len(x[1]), reverse=True):
        count = len(deck_list)
        percentage = (count / len(decks)) * 100
        md_lines.append(f"### {archetype}")
        md_lines.append(f"**Frequency**: {count} decks ({percentage:.1f}%)")
        md_lines.append("")

        for deck in deck_list:
            leader = format_card_name(deck['leader'])
            base = format_card_name(deck['base'])
            filename = sanitize_filename(f"{leader}_{base}")
            player = deck.get('player', 'Unknown')

            md_lines.append(f"- [{player}](decks/{filename}.md) - {deck.get('deck_size', 0)} cards")

        md_lines.append("")

    with open(index_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))

    print(f"✓ Created index file: {index_path}")


if __name__ == '__main__':
    main()
