#!/usr/bin/env python3
"""
Build a card database from the markdown set files.
Creates a JSON lookup for leaders, bases, and units.
"""

import json
import re
from pathlib import Path
from typing import Dict, List


def parse_markdown_table(file_path: Path, section_name: str) -> List[Dict]:
    """Parse a markdown table section from a set file."""
    cards = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the section
    section_pattern = f"## {section_name}\\s*\\n\\n(.*?)(?=\\n##|$)"
    section_match = re.search(section_pattern, content, re.DOTALL)

    if not section_match:
        return cards

    section_content = section_match.group(1)

    # Split into lines
    lines = section_content.strip().split('\n')

    # Skip header and separator
    if len(lines) < 3:
        return cards

    header = lines[0]
    data_lines = lines[2:]  # Skip header and separator

    # Parse each row
    for line in data_lines:
        if not line.strip() or line.startswith('|---'):
            continue

        # Split by | and clean
        cells = [cell.strip() for cell in line.split('|')]
        cells = [c for c in cells if c]  # Remove empty

        if not cells:
            continue

        card = {
            'name': cells[0] if len(cells) > 0 else '',
            'raw_line': line
        }

        cards.append(card)

    return cards


def normalize_card_name(name: str) -> str:
    """Normalize card name for matching."""
    # Remove HTML entities
    name = name.replace('&#39;', "'")
    name = name.replace('&#206;', 'Î')
    name = name.replace('&amp;', '&')

    # Normalize whitespace
    name = ' '.join(name.split())

    # Remove trailing/leading spaces
    name = name.strip()

    return name


def build_database():
    """Build complete card database."""

    set_files = [
        'context/sor.md',
        'context/shd.md',
        'context/twi.md',
        'context/jtl.md',
        'context/lof.md',
        'context/sec.md'
    ]

    database = {
        'leaders': {},
        'bases': {},
        'units': {}
    }

    for set_file in set_files:
        path = Path(set_file)
        if not path.exists():
            print(f"Warning: {set_file} not found")
            continue

        print(f"Processing {path.name}...")

        # Parse leaders
        leaders = parse_markdown_table(path, 'Leaders')
        for card in leaders:
            name = normalize_card_name(card['name'])

            # Add the full name
            database['leaders'][name] = {
                'full_name': name,
                'type': 'Leader',
                'set': path.stem
            }

            # Also add with pipe separator (Han Solo, Worth -> Han Solo | Worth)
            if ', ' in name:
                pipe_version = name.replace(', ', ' | ')
                database['leaders'][pipe_version] = {
                    'full_name': name,
                    'type': 'Leader',
                    'set': path.stem
                }

                # Add individual sides
                sides = name.split(', ')
                for side in sides:
                    side = side.strip()
                    database['leaders'][side] = {
                        'full_name': name,
                        'type': 'Leader',
                        'set': path.stem
                    }

        # Parse bases
        bases = parse_markdown_table(path, 'Bases')
        for card in bases:
            name = normalize_card_name(card['name'])

            # Add the full name
            database['bases'][name] = {
                'full_name': name,
                'type': 'Base',
                'set': path.stem
            }

            # Also add with pipe separator (Base, Name -> Base | Name)
            if ', ' in name:
                pipe_version = name.replace(', ', ' | ')
                database['bases'][pipe_version] = {
                    'full_name': name,
                    'type': 'Base',
                    'set': path.stem
                }

                # Add individual sides
                sides = name.split(', ')
                for side in sides:
                    side = side.strip()
                    database['bases'][side] = {
                        'full_name': name,
                        'type': 'Base',
                        'set': path.stem
                    }

        # Parse units (for disambiguation)
        units = parse_markdown_table(path, 'Units')
        for card in units:
            name = normalize_card_name(card['name'])

            # Add the full name
            database['units'][name] = {
                'full_name': name,
                'type': 'Unit',
                'set': path.stem
            }

            # Also add with pipe separator (Unit, Name -> Unit | Name)
            if ', ' in name:
                pipe_version = name.replace(', ', ' | ')
                database['units'][pipe_version] = {
                    'full_name': name,
                    'type': 'Unit',
                    'set': path.stem
                }

    # Save database
    output_path = Path('data/raw/card_database.json')
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(database, f, indent=2, ensure_ascii=False)

    print(f"\n✓ Card database created: {output_path}")
    print(f"  Leaders: {len(database['leaders'])}")
    print(f"  Bases: {len(database['bases'])}")
    print(f"  Units: {len(database['units'])}")

    return database


if __name__ == '__main__':
    build_database()
