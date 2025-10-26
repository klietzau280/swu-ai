# Schematic 03: Analyze Tournament Data

## Objective
Process validated tournament decklists to extract competitive meta patterns, identify archetypes, and generate statistics for meta documentation.

---

## Prerequisites
- Completed **02-validate-decklists.md**
- Validated JSON exists: `data/raw/tournaments/validated_decks.json`
- Python 3 with standard library (json, collections, statistics)
- Card database built from context/*.md files

---

## Analysis Goals

1. Identify top leader/base pairings
2. Determine most-played cards by aspect
3. Extract common card packages and synergies
4. Calculate mana curves by archetype
5. Classify decks into archetypes (aggro, midrange, control, ramp)
6. Identify meta trends and patterns

---

## Step-by-Step Instructions

### 1. Load Validated Data

```python
import json
from pathlib import Path

with open('data/raw/tournaments/validated_decks.json', 'r') as f:
    decks = json.load(f)

# Filter out decks with validation errors
valid_decks = [d for d in decks if d['validation']['status'] != 'errors']
print(f"Analyzing {len(valid_decks)} valid decks")
```

### 2. Analyze Leader/Base Pairings

Extract and rank all leader/base combinations:

```python
from collections import Counter

archetypes = Counter()
leaders = Counter()
bases = Counter()

for deck in valid_decks:
    leader = deck['leader']
    base = deck['base']
    archetype = f"{leader} / {base}"

    archetypes[archetype] += 1
    leaders[leader] += 1
    bases[base] += 1

# Get top 20 pairings
top_archetypes = archetypes.most_common(20)
```

**Output format:**
```python
[
  ("Han Solo, Worth the Risk / Jedha City", 15),
  ("Luke Skywalker, Faithful Friend / Jedi Temple", 12),
  ...
]
```

**Calculate prevalence:**
```python
for archetype, count in top_archetypes:
    prevalence = count / len(valid_decks) * 100
    print(f"{archetype}: {count} decks ({prevalence:.1f}%)")
```

### 3. Analyze Card Frequency by Aspect

Extract most-played cards and categorize by aspect:

**Note:** Card aspects must be loaded from card database or inferred from deck composition.

```python
card_frequency = Counter()

for deck in valid_decks:
    for card in deck['cards']:
        card_name = card['name']
        count = card['count']
        card_frequency[card_name] += count

# Top 50 overall
top_cards = card_frequency.most_common(50)
```

**Breakdown by aspect:**
For more detailed analysis, load card aspects from markdown database and categorize:

```python
aspect_cards = {
    'Aggression': Counter(),
    'Cunning': Counter(),
    'Vigilance': Counter(),
    'Command': Counter(),
    'Heroism': Counter(),
    'Villainy': Counter()
}

# Categorize cards by their aspects
# (requires parsing aspect info from card database)
```

### 4. Identify Common Card Packages

Find cards that frequently appear together (synergy analysis):

```python
from itertools import combinations

# Build co-occurrence matrix
card_pairs = Counter()

for deck in valid_decks:
    deck_cards = [card['name'] for card in deck['cards']]

    # Look at pairs of cards
    for card1, card2 in combinations(sorted(set(deck_cards)), 2):
        card_pairs[(card1, card2)] += 1

# Filter for high co-occurrence (appear together in 20+ decks)
common_packages = [(cards, count) for cards, count in card_pairs.most_common(30)
                   if count >= 20]
```

**Example output:**
```
("Millennium Falcon | Piece of Junk", "Tech | Source of Insight"): 45 decks
("Chewbacca | Faithful First Mate", "Millennium Falcon | Piece of Junk"): 42 decks
```

### 5. Calculate Mana Curves

For each archetype, calculate mana curve distribution:

**Requirements:**
- Card costs must be loaded from card database
- Group cards by cost (0-10+)
- Calculate average curve per archetype

```python
def get_mana_curve(deck_cards, card_db):
    """Calculate mana curve for a deck."""
    curve = {i: 0 for i in range(11)}  # 0-10 cost

    for card in deck_cards:
        card_name = card['name']
        count = card['count']

        # Lookup cost from card database
        if card_name in card_db['units']:
            cost = card_db['units'][card_name].get('cost', 0)
        elif card_name in card_db['events']:
            cost = card_db['events'][card_name].get('cost', 0)
        elif card_name in card_db['upgrades']:
            cost = card_db['upgrades'][card_name].get('cost', 0)
        else:
            continue

        curve[min(cost, 10)] += count

    return curve

# Calculate average curves by archetype
archetype_curves = {}
for archetype, _ in top_archetypes[:10]:
    archetype_decks = [d for d in valid_decks
                       if f"{d['leader']} / {d['base']}" == archetype]

    curves = [get_mana_curve(d['cards'], card_db) for d in archetype_decks]

    # Average curve
    avg_curve = {cost: sum(c[cost] for c in curves) / len(curves)
                 for cost in range(11)}

    archetype_curves[archetype] = avg_curve
```

### 6. Classify Deck Archetypes

Use heuristics to classify decks into strategic categories:

**Classification heuristics:**

| Archetype | Criteria |
|-----------|----------|
| **Aggro** | - High number of 1-3 cost units (>25 cards)<br>- Low average mana cost (<3.0)<br>- Few expensive units (7+ cost: <4 cards) |
| **Midrange** | - Balanced curve (peak at 3-4 cost)<br>- Average mana cost 3.0-4.5<br>- Mix of early and mid-game units |
| **Control** | - High number of events (>12)<br>- Expensive units (7+ cost: >6 cards)<br>- Average mana cost >4.5 |
| **Ramp** | - Contains ramp cards (Millennium Falcon, Tech, U-Wing, etc.)<br>- Expensive payoffs (7+ cost: >8 cards)<br>- Average mana cost >4.5 |
| **Combo** | - High card overlap with known combo packages<br>- Specific card combinations required |

```python
def classify_archetype(deck, card_db):
    """Classify deck into strategic archetype."""
    cards = deck['cards']
    total_cards = sum(c['count'] for c in cards)

    # Calculate stats
    low_cost_count = 0  # 1-3 cost
    high_cost_count = 0  # 7+ cost
    event_count = 0
    total_cost = 0

    ramp_cards = ["Millennium Falcon | Piece of Junk", "Tech | Source of Insight",
                  "U-Wing Reinforcement", "Resupply"]
    has_ramp = False

    for card in cards:
        name = card['name']
        count = card['count']

        # Get cost from db
        cost = get_card_cost(name, card_db)

        if cost <= 3:
            low_cost_count += count
        if cost >= 7:
            high_cost_count += count

        if name in card_db['events']:
            event_count += count

        if name in ramp_cards:
            has_ramp = True

        total_cost += cost * count

    avg_cost = total_cost / total_cards

    # Classification logic
    if low_cost_count > 25 and avg_cost < 3.0:
        return "Aggro"
    elif has_ramp and high_cost_count > 8:
        return "Ramp"
    elif event_count > 12 and avg_cost > 4.5:
        return "Control"
    else:
        return "Midrange"
```

### 7. Generate Analysis Summary

Compile all statistics into structured output:

```python
analysis = {
    "meta_snapshot": {
        "date": "2025-10-26",
        "decks_analyzed": len(valid_decks),
        "unique_leaders": len(leaders),
        "unique_bases": len(bases),
        "unique_archetypes": len(archetypes)
    },
    "top_archetypes": [
        {
            "pairing": archetype,
            "count": count,
            "prevalence": count / len(valid_decks) * 100,
            "classification": classify_archetype(sample_deck, card_db)
        }
        for archetype, count in top_archetypes
    ],
    "top_leaders": [
        {"name": leader, "count": count}
        for leader, count in leaders.most_common(15)
    ],
    "top_bases": [
        {"name": base, "count": count}
        for base, count in bases.most_common(15)
    ],
    "top_cards": [
        {"name": card, "count": count}
        for card, count in card_frequency.most_common(50)
    ],
    "common_packages": [
        {"cards": list(cards), "count": count}
        for cards, count in common_packages
    ],
    "archetype_distribution": {
        "Aggro": sum(1 for d in valid_decks if classify_archetype(d, card_db) == "Aggro"),
        "Midrange": sum(1 for d in valid_decks if classify_archetype(d, card_db) == "Midrange"),
        "Control": sum(1 for d in valid_decks if classify_archetype(d, card_db) == "Control"),
        "Ramp": sum(1 for d in valid_decks if classify_archetype(d, card_db) == "Ramp")
    }
}

# Save analysis
with open('data/raw/tournaments/meta_analysis.json', 'w') as f:
    json.dump(analysis, f, indent=2, ensure_ascii=False)
```

---

## Analysis Script Template

Use existing `scripts/analyze_decks.py` or create enhanced version:

```bash
python3 scripts/analyze_decks.py data/raw/tournaments/validated_decks.json
```

**Script should output:**
1. Console summary with key statistics
2. JSON file with complete analysis: `data/raw/tournaments/meta_analysis.json`
3. CSV files for easy viewing (optional):
   - `top_archetypes.csv`
   - `top_cards.csv`
   - `mana_curves.csv`

---

## Output Files

| File | Location | Description |
|------|----------|-------------|
| `meta_analysis.json` | `data/raw/tournaments/` | Complete analysis results in structured format |
| `top_archetypes.csv` | `data/raw/tournaments/` | Leader/base pairings with frequencies (optional) |
| `top_cards.csv` | `data/raw/tournaments/` | Most-played cards across all decks (optional) |

---

## Success Criteria

✅ Top 20 leader/base pairings identified with frequencies
✅ Top 50 most-played cards extracted
✅ Common card packages identified (20+ co-occurrences)
✅ Decks classified into archetypes (aggro/midrange/control/ramp)
✅ Mana curves calculated for top 10 archetypes
✅ `meta_analysis.json` created with comprehensive data

---

## Analysis Output Format

### Console Summary Example
```
=== META ANALYSIS REPORT ===

Decks Analyzed: 195
Unique Leaders: 42
Unique Bases: 38
Unique Leader/Base Pairings: 87

Top 5 Archetypes:
1. Han Solo, Worth the Risk / Jedha City - 15 decks (7.7%) [Midrange]
2. Luke Skywalker, Faithful Friend / Jedi Temple - 12 decks (6.2%) [Aggro]
3. Darth Vader, Dark Lord of the Sith / Kestro City - 10 decks (5.1%) [Ramp]
4. Grand Admiral Thrawn / Administrator's Tower - 8 decks (4.1%) [Control]
5. Bossk, Hunting His Prey / Energy Conversion Lab - 7 decks (3.6%) [Aggro]

Top 5 Cards:
1. Millennium Falcon | Piece of Junk - 142 copies across 47 decks
2. Tech | Source of Insight - 135 copies across 45 decks
3. Chewbacca | Faithful First Mate - 98 copies across 49 decks
4. Blue Leader | Scarif Air Support - 87 copies across 29 decks
5. Hotshot DL-44 Blaster - 76 copies across 38 decks

Archetype Distribution:
- Aggro: 52 decks (26.7%)
- Midrange: 89 decks (45.6%)
- Control: 31 decks (15.9%)
- Ramp: 23 decks (11.8%)

Common Packages:
- Ramp Package: Millennium Falcon + Tech + U-Wing (45 decks)
- Cunning Core: Confiscate + Waylay + Han Solo Leader (38 decks)
- Aggro Base: Chewbacca + Blue Leader + Hotshot (29 decks)
```

---

## Advanced Analysis (Optional)

### Win Rate Analysis
If tournament results are available (placement data in deck names or metadata):
- Extract placement information (1st, Top 8, etc.)
- Calculate win rates by archetype
- Identify overperforming/underperforming pairings

### Aspect Synergy Analysis
Analyze which aspect combinations are most successful:
```python
aspect_combinations = Counter()
for deck in valid_decks:
    leader_aspects = get_leader_aspects(deck['leader'], card_db)
    combo = tuple(sorted(leader_aspects))
    aspect_combinations[combo] += 1
```

### Meta Evolution
If analyzing multiple time periods:
- Track archetype rise/fall over time
- Identify emerging strategies
- Detect format shifts

---

## Troubleshooting

### Issue: Card costs not available
**Solution:** Ensure card database includes cost information parsed from markdown files

### Issue: Classification producing too many "Midrange"
**Solution:** Refine classification thresholds based on actual data distribution

### Issue: Card packages too generic
**Solution:** Increase co-occurrence threshold (e.g., 30+ decks instead of 20+)

---

## Next Steps
Proceed to **06-format-meta-documents.md** to convert analysis results into markdown documentation.
