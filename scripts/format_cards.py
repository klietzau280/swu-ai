#!/usr/bin/env python3
"""Format Star Wars Unlimited card data into markdown files.

This script processes raw JSON card data fetched from the Star Wars Unlimited API
and formats it into well-organized markdown documentation files.

Usage:
    python3 scripts/format_cards.py
"""

import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict

SET_NAMES = {
    "sor": "Spark of Rebellion",
    "shd": "Shadows of the Galaxy",
    "twi": "Twilight of the Republic",
    "jtl": "Jump to Lightspeed",
    "lof": "Legends of the Force",
    "sec": "Secrets of Power"
}

def format_aspects(aspects):
    """Format aspects list into a readable string."""
    if not aspects:
        return "-"
    return ", ".join(aspects)

def format_traits(traits):
    """Format traits list into a readable string."""
    if not traits:
        return "-"
    return ", ".join(traits)

def format_abilities(card):
    """Format card abilities text."""
    text = card.get("FrontText", "")
    if not text:
        return "-"
    # Replace newlines with <br> for better markdown formatting
    return text.replace("\n", "<br>")

def get_cost(card):
    """Get card cost as integer for sorting."""
    cost = card.get("Cost", "0")
    try:
        return int(cost)
    except:
        return 0

def format_leader_row(card):
    """Format a leader card as a markdown table row."""
    name = card.get("Name", "")
    subtitle = card.get("Subtitle", "")
    if subtitle:
        name = f"{name}, {subtitle}"

    cost = card.get("Cost", "-")
    hp = card.get("HP", "-")
    power = card.get("Power", "-")
    aspects = format_aspects(card.get("Aspects", []))
    abilities = format_abilities(card)

    return f"| {name} | {cost} | {hp} | {power} | {aspects} | {abilities} |"

def format_base_row(card):
    """Format a base card as a markdown table row."""
    name = card.get("Name", "")
    subtitle = card.get("Subtitle", "")
    if subtitle:
        name = f"{name}, {subtitle}"

    cost = card.get("Cost", "-")
    hp = card.get("HP", "-")
    aspects = format_aspects(card.get("Aspects", []))
    abilities = format_abilities(card)

    return f"| {name} | {cost} | {hp} | {aspects} | {abilities} |"

def format_unit_row(card):
    """Format a unit card as a markdown table row."""
    name = card.get("Name", "")
    subtitle = card.get("Subtitle", "")
    if subtitle:
        name = f"{name}, {subtitle}"

    cost = card.get("Cost", "-")
    hp = card.get("HP", "-")
    power = card.get("Power", "-")
    arenas = card.get("Arenas", [])
    arena = arenas[0] if arenas else "-"
    aspects = format_aspects(card.get("Aspects", []))
    traits = format_traits(card.get("Traits", []))
    abilities = format_abilities(card)

    return f"| {name} | {cost} | {hp} | {power} | {arena} | {aspects} | {traits} | {abilities} |"

def format_event_row(card):
    """Format an event card as a markdown table row."""
    name = card.get("Name", "")
    subtitle = card.get("Subtitle", "")
    if subtitle:
        name = f"{name}, {subtitle}"

    cost = card.get("Cost", "-")
    aspects = format_aspects(card.get("Aspects", []))
    abilities = format_abilities(card)

    return f"| {name} | {cost} | {aspects} | {abilities} |"

def format_upgrade_row(card):
    """Format an upgrade card as a markdown table row."""
    name = card.get("Name", "")
    subtitle = card.get("Subtitle", "")
    if subtitle:
        name = f"{name}, {subtitle}"

    cost = card.get("Cost", "-")
    hp = card.get("HP", "-")
    power = card.get("Power", "-")
    aspects = format_aspects(card.get("Aspects", []))
    abilities = format_abilities(card)

    return f"| {name} | {cost} | {hp} | {power} | {aspects} | {abilities} |"

def process_set(set_code):
    """Process a single set and generate markdown."""
    input_file = Path(f"data/raw/{set_code}.json")
    output_file = Path(f"context/{set_code}.md")

    # Read JSON data
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    total_cards = data.get("total_cards", 0)
    cards = data.get("data", [])

    # Group cards by type
    grouped = defaultdict(list)
    for card in cards:
        card_type = card.get("Type", "Unknown")
        grouped[card_type].append(card)

    # Sort cards within each type by cost
    for card_type in grouped:
        grouped[card_type].sort(key=get_cost)

    # Generate markdown
    set_name = SET_NAMES.get(set_code, set_code.upper())
    today = datetime.now().strftime("%Y-%m-%d")

    lines = [
        f"# {set_name}",
        "",
        f"**Set Code:** {set_code}",
        f"**Fetched:** {today}",
        f"**Total Cards:** {total_cards}",
        ""
    ]

    # Leaders section
    if "Leader" in grouped:
        lines.extend([
            "## Leaders",
            "",
            "| Name | Cost | HP | Power | Aspects | Abilities |",
            "|------|------|-------|-------|---------|-----------|"
        ])
        for card in grouped["Leader"]:
            lines.append(format_leader_row(card))
        lines.append("")

    # Bases section
    if "Base" in grouped:
        lines.extend([
            "## Bases",
            "",
            "| Name | Cost | HP | Aspects | Abilities |",
            "|------|------|-------|---------|-----------|"
        ])
        for card in grouped["Base"]:
            lines.append(format_base_row(card))
        lines.append("")

    # Units section
    if "Unit" in grouped:
        lines.extend([
            "## Units",
            "",
            "| Name | Cost | HP | Power | Arena | Aspects | Traits | Abilities |",
            "|------|------|-------|-------|-------|---------|--------|-----------|"
        ])
        for card in grouped["Unit"]:
            lines.append(format_unit_row(card))
        lines.append("")

    # Events section
    if "Event" in grouped:
        lines.extend([
            "## Events",
            "",
            "| Name | Cost | Aspects | Abilities |",
            "|------|------|---------|-----------|"
        ])
        for card in grouped["Event"]:
            lines.append(format_event_row(card))
        lines.append("")

    # Upgrades section
    if "Upgrade" in grouped:
        lines.extend([
            "## Upgrades",
            "",
            "| Name | Cost | HP Bonus | Power Bonus | Aspects | Abilities |",
            "|------|------|----------|-------------|---------|-----------|"
        ])
        for card in grouped["Upgrade"]:
            lines.append(format_upgrade_row(card))
        lines.append("")

    # Write markdown file
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    return len(cards)

def main():
    """Process all sets."""
    total = 0
    for set_code in ["sor", "shd", "twi", "jtl", "lof", "sec"]:
        count = process_set(set_code)
        print(f"Processed {set_code}: {count} cards")
        total += count

    print(f"\nTotal cards processed: {total}")

if __name__ == "__main__":
    main()
