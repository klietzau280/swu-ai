# Schematic 02: Validate Tournament Decklists

## Objective
Cross-reference scraped tournament decklists against the authoritative card database (context/*.md files) to ensure all cards are correctly identified and categorized.

---

## Prerequisites
- Completed **01-scrape-decklists.md**
- Tournament JSON file exists: `data/raw/tournaments/tournament_decks_*.json`
- Card set markdown files exist: `context/{sor,shd,twi,jtl,lof,sec}.md`
- Python 3 with standard library (json, re, pathlib)

---

## Validation Goals

1. **Build Card Database** from authoritative set markdown files
2. **Normalize Card Names** to handle HTML entities and formatting variations
3. **Validate Leaders** are real leader cards
4. **Validate Bases** are real base cards
5. **Validate Mainboard Cards** exist in card database
6. **Flag Errors** for missing or misidentified cards
7. **Output Clean Data** for analysis phase

---

## Step-by-Step Instructions

### 1. Build Card Database from Set Markdowns

Parse all 6 set markdown files to extract card names by type:

**Card types to extract:**
- Leaders (from "## Leaders" sections)
- Bases (from "## Bases" sections)
- Units (from "## Units" sections)
- Events (from "## Events" sections)
- Upgrades (from "## Upgrades" sections)

**Parsing strategy:**
Each set markdown uses markdown tables with this structure:
```markdown
## Leaders
| Name | Front | Back | Aspects |
|------|-------|------|---------|
| Han Solo, Worth the Risk | HP:8, Deploy 7 | HP:15, Action 2 | Aggression, Heroism |
```

Extract card names from the "Name" column (first column after the `|`).

**Expected database structure:**
```python
{
  "leaders": {
    "Han Solo, Worth the Risk": {"set": "shd", "type": "leader"},
    "Luke Skywalker, Faithful Friend": {"set": "shd", "type": "leader"},
    ...
  },
  "bases": {
    "Jedha City": {"set": "shd", "type": "base"},
    "Dagobah Swamp": {"set": "twi", "type": "base"},
    ...
  },
  "units": {
    "Millennium Falcon | Piece of Junk": {"set": "sor", "cost": 3, "type": "unit"},
    "Chewbacca | Faithful First Mate": {"set": "sor", "cost": 5, "type": "unit"},
    ...
  },
  "events": { ... },
  "upgrades": { ... }
}
```

### 2. Normalize Card Names

Scraped card names may contain HTML entities. Create normalization function:

**HTML entities to handle:**
- `&#39;` → `'` (apostrophe)
- `&#206;` → `Î` (I with circumflex)
- `&amp;` → `&` (ampersand)
- `&quot;` → `"` (quote)

**Additional normalization:**
- Strip leading/trailing whitespace
- Collapse multiple spaces to single space
- Remove leading `| ` if present (scraper artifact)

**Example transformations:**
```
"Qui-Gon Jinn | The Negotiations Will Be Short" → "Qui-Gon Jinn | The Negotiations Will Be Short"
"Chirrut Îmwe | Blind But Not Deaf" → "Chirrut Îmwe | Blind But Not Deaf"
"Mother Talzin | Power Through Magick" → "Mother Talzin | Power Through Magick"
```

### 3. Validate Each Decklist

For each deck in the tournament JSON:

#### A. Validate Leader
```python
normalized_leader = normalize_name(deck['leader'])
if normalized_leader not in card_db['leaders']:
    # Flag error: leader not found
    # Attempt fuzzy match for suggestions
    # Record error for reporting
```

#### B. Validate Base
```python
normalized_base = normalize_name(deck['base'])
if normalized_base not in card_db['bases']:
    # Flag error: base not found
    # Check if it's actually a leader (common scraper error)
    # Attempt fuzzy match for suggestions
```

#### C. Validate Mainboard Cards
```python
for card in deck['cards']:
    normalized_name = normalize_name(card['name'])

    # Search across all card types
    found = False
    for card_type in ['units', 'events', 'upgrades']:
        if normalized_name in card_db[card_type]:
            found = True
            break

    if not found:
        # Flag error: card not found
        # Attempt fuzzy match for suggestions
```

#### D. Validate Deck Size
```python
total_cards = sum(card['count'] for card in deck['cards'])
if total_cards != 50:
    # Flag warning: non-standard deck size
```

### 4. Error Handling and Corrections

**Common issues and auto-corrections:**

| Issue | Auto-Fix Strategy |
|-------|-------------------|
| Leader/base swapped | Check if "leader" exists in bases DB and "base" exists in leaders DB, then swap |
| Missing pipe separator | Search for partial match: "Millennium Falcon Piece of Junk" → "Millennium Falcon \| Piece of Junk" |
| HTML entities | Apply normalization function |
| Extra whitespace | Strip and collapse spaces |
| Case variations | Perform case-insensitive lookup (but preserve original casing) |

**Fuzzy matching for unknown cards:**
- Use Levenshtein distance or similar algorithm
- Suggest corrections with >80% similarity
- Manual review required for <80% similarity

### 5. Generate Validation Report

Track statistics during validation:

```python
stats = {
    "total_decks": 0,
    "valid_decks": 0,
    "decks_with_errors": 0,
    "leader_errors": 0,
    "base_errors": 0,
    "card_errors": 0,
    "auto_corrections": 0,
    "unknown_cards": []
}
```

### 6. Output Validated JSON

Create cleaned output file: `data/raw/tournaments/validated_decks.json`

**Output structure:**
```json
[
  {
    "url": "https://melee.gg/Decklist/View/...",
    "uuid": "...",
    "scraped_at": "...",
    "deck_name": "...",
    "player": "...",
    "leader": "Han Solo, Worth the Risk",  // Normalized and validated
    "base": "Jedha City",                   // Normalized and validated
    "deck_size": 50,
    "cards": [
      {"count": 3, "name": "Millennium Falcon | Piece of Junk"},  // Normalized
      ...
    ],
    "validation": {
      "status": "valid",  // or "valid_with_corrections", "errors"
      "corrections_made": [],
      "errors": []
    }
  },
  ...
]
```

---

## Validation Python Script Template

Create `scripts/validate_decks.py`:

```python
#!/usr/bin/env python3
"""
Validate tournament decklists against card database.
"""
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

def build_card_database() -> Dict:
    """Parse context/*.md files to build card database."""
    db = {"leaders": {}, "bases": {}, "units": {}, "events": {}, "upgrades": {}}
    sets = ["sor", "shd", "twi", "jtl", "lof", "sec"]

    for set_code in sets:
        md_file = Path(f"context/{set_code}.md")
        if not md_file.exists():
            print(f"Warning: {md_file} not found")
            continue

        content = md_file.read_text(encoding='utf-8')

        # Extract cards by section
        # Parse markdown tables for each card type
        # Add to respective db dictionaries

    return db

def normalize_name(name: str) -> str:
    """Normalize card name for matching."""
    name = name.replace('&#39;', "'")
    name = name.replace('&#206;', 'Î')
    name = name.replace('&amp;', '&')
    name = name.replace('&quot;', '"')
    name = name.strip().lstrip('| ')
    name = ' '.join(name.split())  # Collapse whitespace
    return name

def validate_deck(deck: Dict, card_db: Dict) -> Tuple[Dict, List[str]]:
    """Validate a single deck against card database."""
    errors = []
    corrections = []

    # Validate leader
    # Validate base
    # Validate cards
    # Check deck size

    return {
        "status": "valid" if not errors else "errors",
        "corrections_made": corrections,
        "errors": errors
    }, errors

def main():
    # Load card database
    card_db = build_card_database()

    # Load tournament data
    tournament_files = list(Path("data/raw/tournaments").glob("tournament_decks_*.json"))
    if not tournament_files:
        print("Error: No tournament deck files found")
        return

    latest_file = max(tournament_files, key=lambda p: p.stat().st_mtime)
    print(f"Validating: {latest_file}")

    with open(latest_file, 'r', encoding='utf-8') as f:
        decks = json.load(f)

    # Validate each deck
    validated_decks = []
    stats = {"total": len(decks), "valid": 0, "errors": 0}

    for deck in decks:
        validation_result, errors = validate_deck(deck, card_db)
        deck['validation'] = validation_result
        validated_decks.append(deck)

        if not errors:
            stats['valid'] += 1
        else:
            stats['errors'] += 1

    # Write validated output
    output_file = Path("data/raw/tournaments/validated_decks.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(validated_decks, f, indent=2, ensure_ascii=False)

    # Print report
    print(f"\nValidation complete:")
    print(f"  Total decks: {stats['total']}")
    print(f"  Valid: {stats['valid']} ({stats['valid']/stats['total']*100:.1f}%)")
    print(f"  With errors: {stats['errors']}")
    print(f"\nOutput: {output_file}")

if __name__ == '__main__':
    main()
```

---

## Output Files

| File | Location | Description |
|------|----------|-------------|
| `validated_decks.json` | `data/raw/tournaments/` | Cleaned and validated decklist data |
| `validation_report.txt` | `data/raw/tournaments/` | Detailed error report (optional) |

---

## Success Criteria

✅ Card database built from all 6 set markdowns
✅ All card names normalized consistently
✅ >95% of decks validated successfully
✅ Leaders and bases correctly identified
✅ Unknown cards flagged with suggestions
✅ `validated_decks.json` created with validation metadata

---

## Validation Report Format

```
=== VALIDATION REPORT ===

Total Decks: 200
Valid Decks: 195 (97.5%)
Decks with Errors: 5 (2.5%)

Error Breakdown:
- Leader not found: 2
- Base not found: 1
- Unknown cards: 3
- Deck size issues: 1

Auto-corrections: 47
- Leader/base swap: 12
- HTML entity fixes: 35

Unknown Cards:
1. "Millenium Falcon | Piece of Junk" → Suggestion: "Millennium Falcon | Piece of Junk"
2. "Chirrut Imwe | Blind But Not Deaf" → Suggestion: "Chirrut Îmwe | Blind But Not Deaf"
```

---

## Troubleshooting

### Issue: Many leader/base validation errors
**Cause:** Scraper may incorrectly identify leader vs base
**Solution:** Implement auto-swap logic - check if "leader" exists in bases DB

### Issue: Cards with special characters fail validation
**Cause:** Character encoding mismatch
**Solution:** Ensure both scraper output and markdown parsing use UTF-8

### Issue: Pipe-separated cards not matching
**Example:** "Millennium Falcon | Piece of Junk" vs "Millennium Falcon| Piece of Junk"
**Solution:** Normalize whitespace around pipe character

---

## Next Steps
Proceed to **03-discover-combos.md** to analyze all cards and discover hidden combos that can break the meta!
