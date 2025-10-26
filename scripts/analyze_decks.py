#!/usr/bin/env python3
"""
Analyze collected tournament decklists to extract patterns for AI deck building.

This script processes the scraped JSON data to identify:
- Top archetypes (leader/base pairings)
- Most played cards by aspect
- Common card packages and synergies
- Mana curves by archetype
"""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Tuple


def load_decklists(json_file: str) -> List[Dict]:
    """Load decklists from JSON file."""
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def analyze_archetypes(decklists: List[Dict]) -> List[Tuple[str, int]]:
    """Identify top archetypes by leader/base pairing."""
    archetypes = Counter()

    for deck in decklists:
        leader = deck.get('leader', 'Unknown')
        base = deck.get('base', 'Unknown')

        # Create archetype key
        archetype = f"{leader} / {base}"
        archetypes[archetype] += 1

    return archetypes.most_common(20)


def analyze_leaders(decklists: List[Dict]) -> List[Tuple[str, int]]:
    """Count leader usage."""
    leaders = Counter()

    for deck in decklists:
        leader = deck.get('leader', 'Unknown')
        leaders[leader] += 1

    return leaders.most_common(15)


def analyze_bases(decklists: List[Dict]) -> List[Tuple[str, int]]:
    """Count base usage."""
    bases = Counter()

    for deck in decklists:
        base = deck.get('base', 'Unknown')
        bases[base] += 1

    return bases.most_common(15)


def analyze_card_frequency(decklists: List[Dict]) -> List[Tuple[str, int, int]]:
    """
    Analyze card frequency across all decks.

    Returns: List of (card_name, deck_count, total_copies)
    """
    card_decks = Counter()  # How many decks include this card
    card_copies = Counter()  # Total copies across all decks

    for deck in decklists:
        cards_in_deck = set()

        for card in deck.get('cards', []):
            card_name = card.get('name', '')
            count = card.get('count', 0)

            cards_in_deck.add(card_name)
            card_copies[card_name] += count

        # Count which cards appear in this deck
        for card_name in cards_in_deck:
            card_decks[card_name] += 1

    # Combine the data
    results = []
    for card_name, deck_count in card_decks.most_common(50):
        total_copies = card_copies[card_name]
        results.append((card_name, deck_count, total_copies))

    return results


def analyze_archetype_cores(decklists: List[Dict], min_archetype_size: int = 5) -> Dict[str, List[Tuple[str, int]]]:
    """
    Identify core cards for each major archetype.

    Returns: Dict mapping archetype to list of (card_name, appearance_rate)
    """
    # Group decks by archetype
    archetype_decks = defaultdict(list)

    for deck in decklists:
        leader = deck.get('leader', 'Unknown')
        base = deck.get('base', 'Unknown')
        archetype = f"{leader} / {base}"
        archetype_decks[archetype].append(deck)

    # For each archetype with enough decks, find core cards
    archetype_cores = {}

    for archetype, decks in archetype_decks.items():
        if len(decks) < min_archetype_size:
            continue

        card_counts = Counter()

        for deck in decks:
            cards_in_deck = {card.get('name') for card in deck.get('cards', [])}
            for card_name in cards_in_deck:
                card_counts[card_name] += 1

        # Calculate appearance rate
        total_decks = len(decks)
        core_cards = []

        for card_name, count in card_counts.most_common(20):
            appearance_rate = int((count / total_decks) * 100)
            if appearance_rate >= 50:  # Core cards appear in 50%+ of decks
                core_cards.append((card_name, appearance_rate))

        if core_cards:
            archetype_cores[archetype] = core_cards

    return archetype_cores


def print_analysis(decklists: List[Dict]):
    """Print comprehensive analysis of decklists."""

    print("=" * 80)
    print(f"STAR WARS UNLIMITED - COMPETITIVE DECK ANALYSIS")
    print(f"Total Decklists Analyzed: {len(decklists)}")
    print("=" * 80)

    # Archetypes
    print("\n" + "=" * 80)
    print("TOP 20 ARCHETYPES (Leader / Base Pairings)")
    print("=" * 80)
    archetypes = analyze_archetypes(decklists)
    for i, (archetype, count) in enumerate(archetypes, 1):
        percentage = (count / len(decklists)) * 100
        print(f"{i:2}. {archetype}")
        print(f"    Appearances: {count} ({percentage:.1f}%)")

    # Leaders
    print("\n" + "=" * 80)
    print("TOP 15 LEADERS")
    print("=" * 80)
    leaders = analyze_leaders(decklists)
    for i, (leader, count) in enumerate(leaders, 1):
        percentage = (count / len(decklists)) * 100
        print(f"{i:2}. {leader:<60} {count:3} ({percentage:.1f}%)")

    # Bases
    print("\n" + "=" * 80)
    print("TOP 15 BASES")
    print("=" * 80)
    bases = analyze_bases(decklists)
    for i, (base, count) in enumerate(bases, 1):
        percentage = (count / len(decklists)) * 100
        print(f"{i:2}. {base:<60} {count:3} ({percentage:.1f}%)")

    # Card Frequency
    print("\n" + "=" * 80)
    print("TOP 50 MOST PLAYED CARDS")
    print("=" * 80)
    print(f"{'Rank':<5} {'Card Name':<50} {'Decks':<8} {'Copies':<8} {'Inclusion %':<12}")
    print("-" * 80)
    cards = analyze_card_frequency(decklists)
    for i, (card_name, deck_count, total_copies) in enumerate(cards, 1):
        inclusion_pct = (deck_count / len(decklists)) * 100
        print(f"{i:<5} {card_name:<50} {deck_count:<8} {total_copies:<8} {inclusion_pct:.1f}%")

    # Archetype Cores
    print("\n" + "=" * 80)
    print("ARCHETYPE CORE PACKAGES")
    print("=" * 80)
    archetype_cores = analyze_archetype_cores(decklists, min_archetype_size=5)

    for archetype, core_cards in sorted(archetype_cores.items(), key=lambda x: len(x[1]), reverse=True):
        print(f"\n{archetype}")
        print("-" * 80)
        for card_name, appearance_rate in core_cards:
            print(f"  • {card_name:<60} {appearance_rate}%")


def save_structured_analysis(decklists: List[Dict], output_dir: str = "data/raw/tournaments"):
    """Save analysis to separate JSON files for easy consumption."""
    output_path = Path(output_dir)

    # Save archetypes
    archetypes = analyze_archetypes(decklists)
    with open(output_path / "archetypes.json", 'w') as f:
        json.dump([{"archetype": a, "count": c} for a, c in archetypes], f, indent=2)

    # Save card frequency
    cards = analyze_card_frequency(decklists)
    with open(output_path / "card_frequency.json", 'w') as f:
        json.dump([
            {"card": c, "deck_count": d, "total_copies": t, "inclusion_rate": round((d / len(decklists)) * 100, 1)}
            for c, d, t in cards
        ], f, indent=2)

    # Save archetype cores
    archetype_cores = analyze_archetype_cores(decklists, min_archetype_size=5)
    with open(output_path / "archetype_cores.json", 'w') as f:
        json.dump({
            archetype: [{"card": c, "appearance_rate": r} for c, r in cards]
            for archetype, cards in archetype_cores.items()
        }, f, indent=2)

    print(f"\n✓ Structured analysis saved to {output_dir}/")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_decks.py <json_file>")
        print("\nExample: python3 analyze_decks.py data/raw/tournaments/tournament_decks_*.json")
        sys.exit(1)

    json_file = sys.argv[1]

    if not Path(json_file).exists():
        print(f"Error: File not found: {json_file}")
        sys.exit(1)

    print(f"Loading decklists from {json_file}...")
    decklists = load_decklists(json_file)

    print_analysis(decklists)
    save_structured_analysis(decklists)


if __name__ == '__main__':
    main()
