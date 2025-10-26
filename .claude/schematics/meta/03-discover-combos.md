# Schematic 03: Discover Hidden Combos and Meta-Breaking Synergies

## Objective
Analyze all cards across the 6 sets to identify unexploited synergies, hidden combos, and innovative strategies that can break the current competitive meta.

---

## Prerequisites
- Card database built from `context/{sor,shd,twi,jtl,lof,sec}.md`
- Tournament meta analysis from **02-validate-decklists.md** (to know what's popular)
- Complete rules understanding from `context/swu-*.md` files
- Python 3 with standard library

---

## Discovery Goals

This phase goes beyond copying tournament decks - it discovers **what tournament players haven't tried yet**:

1. Find powerful card combinations with low meta representation (<5% usage)
2. Identify keyword synergies (Ambush chains, Coordinate loops, etc.)
3. Discover cost-cheating combos and resource acceleration
4. Spot counter-meta tech cards that punish popular archetypes
5. Exploit trait-based synergies across all sets
6. Generate AI-recommended "meta-breaking" deck concepts

---

## Step-by-Step Instructions

### 1. Build Comprehensive Card Database

Parse all 6 set markdown files to extract **complete card data**:

```python
def build_full_card_database():
    """Build complete database with all card attributes."""

    db = {
        'leaders': {},
        'bases': {},
        'units': {},
        'events': {},
        'upgrades': {}
    }

    sets = ['sor', 'shd', 'twi', 'jtl', 'lof', 'sec']

    for set_code in sets:
        md_file = Path(f'context/{set_code}.md')
        content = md_file.read_text(encoding='utf-8')

        # Parse each card type section
        # Extract for each card:
        # - Name
        # - Cost
        # - Type (Unit/Event/Upgrade)
        # - Arena (Ground/Space for units)
        # - Power/HP (for units)
        # - Aspects (from text or headers)
        # - Traits (REBEL, FORCE, VEHICLE, etc.)
        # - Keywords (Ambush, Coordinate, Sentinel, etc.)
        # - Abilities (full text)
        # - Set code

    return db
```

**Key data to extract:**

| Field | Examples | Usage |
|-------|----------|-------|
| Name | "Millennium Falcon \| Piece of Junk" | Unique identifier |
| Cost | 3 | Mana curve, cost-reduction combos |
| Type | Unit/Event/Upgrade | Deck composition |
| Arena | Ground/Space | Arena balance analysis |
| Power/HP | 3/3 | Combat math, Coordinate value |
| Aspects | Heroism, Cunning | Aspect penalty calculation |
| Traits | VEHICLE, REBEL | Coordinate targets, trait synergies |
| Keywords | Ambush, Restore | Keyword combo detection |
| Abilities | Full text | Synergy discovery |

### 2. Load Tournament Meta Baseline

Load validated tournament data to establish what's **already known**:

```python
with open('data/raw/tournaments/validated_decks.json', 'r') as f:
    tournament_decks = json.load(f)

# Calculate meta representation
card_usage = Counter()
for deck in tournament_decks:
    for card in deck['cards']:
        card_usage[card['name']] += 1

# Cards are "under-represented" if they appear in <5% of decks
total_decks = len(tournament_decks)
threshold = total_decks * 0.05

underused_cards = [card for card, count in card_usage.items()
                   if count < threshold]
```

### 3. Identify Cost-Cheating Combos

Find combinations that accelerate resources or reduce costs:

#### A. Resource Generation
Cards that create extra resources per turn:
```python
resource_generators = [
    "Millennium Falcon | Piece of Junk",  # +1 resource/turn
    "Tech | Source of Insight",           # +1 resource when played
    "U-Wing Reinforcement",               # +1 resource when played
    "Resupply",                           # Event: +2 resources
    # ... parse from card database
]
```

**Combo pattern: Ramp Package**
```
Turn 1: Tech (gain 1 resource) → 3 total
Turn 2: Millennium Falcon (gain 1 resource) → 5 total next turn
Turn 3: 6 resources → Deploy 6-cost threat 2 turns early
```

#### B. Cost Reduction
Cards with Coordinate and high-power units:
```python
def find_coordinate_combos(card_db):
    """Find optimal Coordinate chains."""

    combos = []

    # Find units with Coordinate
    coordinate_units = [card for card in card_db['units'].values()
                        if 'Coordinate' in card.get('keywords', [])]

    for coord_unit in coordinate_units:
        # Find high-power units sharing traits
        traits = coord_unit.get('traits', [])

        for trait in traits:
            # Find units with matching trait and high power
            enablers = [card for card in card_db['units'].values()
                       if trait in card.get('traits', [])
                       and card.get('power', 0) >= 3]

            if enablers:
                combos.append({
                    'coordinate_unit': coord_unit['name'],
                    'cost': coord_unit['cost'],
                    'enablers': [e['name'] for e in enablers[:3]],
                    'max_discount': max(e['power'] for e in enablers),
                    'trait': trait
                })

    return combos
```

#### C. Free Plays
Cards that can be played for free or at huge discount:
```python
free_play_enablers = [
    # Cards with "When X, you may play a unit for free"
    # Cards that reduce costs to 0
    # Cards with "Deploy" effects
    # Parse from abilities text
]
```

### 4. Discover Keyword Synergies

#### A. Ambush Chains
Cards with Ambush + effects that trigger on play:

```python
def find_ambush_synergies(card_db):
    """Identify Ambush timing exploitation."""

    # Cards with Ambush keyword
    ambush_cards = [card for card in card_db['units'].values()
                    if 'Ambush' in card.get('keywords', [])]

    # Cards that trigger on unit entry
    etb_effects = [card for card in card_db['units'].values()
                   if 'When Played:' in card.get('abilities', '')]

    synergies = []

    for ambush in ambush_cards:
        for etb in etb_effects:
            # Check trait overlap for Coordinate
            if any(t in etb.get('traits', []) for t in ambush.get('traits', [])):
                synergies.append({
                    'ambush_card': ambush['name'],
                    'combo_card': etb['name'],
                    'synergy': 'Play ETB unit with Coordinate, then Ambush another unit with shared trait',
                    'traits': list(set(ambush.get('traits', [])) & set(etb.get('traits', [])))
                })

    return synergies
```

#### B. Restore Loops
Cards with Restore that can be triggered repeatedly:

```python
def find_restore_synergies(card_db):
    """Identify Restore loop potential."""

    restore_cards = [card for card in card_db['units'].values()
                     if 'Restore' in card.get('keywords', [])]

    # Find cards that can repeatedly damage your own units
    damage_enablers = [card for card in card_db['units'].values()
                       if 'deal' in card.get('abilities', '').lower()
                       and 'damage' in card.get('abilities', '').lower()]

    # Restore + self-damage = infinite value
    return {'restore_units': restore_cards, 'enablers': damage_enablers}
```

#### C. Sentinel Walls
High HP units with Sentinel to lock down ground/space:

```python
def find_sentinel_lockdowns(card_db):
    """Find Sentinel + high HP = unbreakable walls."""

    sentinel_units = [card for card in card_db['units'].values()
                      if 'Sentinel' in card.get('keywords', [])
                      and card.get('hp', 0) >= 6]

    # Group by arena
    ground_walls = [u for u in sentinel_units if u.get('arena') == 'Ground']
    space_walls = [u for u in sentinel_units if u.get('arena') == 'Space']

    return {'ground': ground_walls, 'space': space_walls}
```

### 5. Exploit Trait-Based Synergies

#### A. Trait Frequency Analysis
```python
def analyze_trait_density(card_db):
    """Find traits with many cheap, powerful units."""

    trait_stats = defaultdict(lambda: {'units': [], 'avg_cost': 0, 'total_power': 0})

    for card in card_db['units'].values():
        for trait in card.get('traits', []):
            trait_stats[trait]['units'].append(card)
            trait_stats[trait]['total_power'] += card.get('power', 0)

    # Identify "deep" traits with 15+ units
    deep_traits = {trait: stats for trait, stats in trait_stats.items()
                   if len(stats['units']) >= 15}

    return deep_traits
```

**Example exploitable traits:**
- REBEL (many cheap units + Coordinate synergy)
- FORCE (triggered ability chains)
- VEHICLE (high power for Coordinate discounts)
- IMPERIAL (control + removal synergies)

#### B. Cross-Trait Combos
Cards with multiple traits enable multiple Coordinate targets:

```python
multi_trait_units = [card for card in card_db['units'].values()
                     if len(card.get('traits', [])) >= 2]
```

### 6. Identify Counter-Meta Tech

#### A. Anti-Aggro Tech
Cards that punish aggressive strategies:

```python
def find_anti_aggro(card_db, tournament_meta):
    """Find cards that counter popular aggro decks."""

    # Identify aggro meta share
    aggro_decks = sum(1 for d in tournament_meta
                      if classify_archetype(d) == 'Aggro')

    if aggro_decks / len(tournament_meta) > 0.25:  # 25%+ of meta
        # Find anti-aggro cards
        tech_cards = []

        # High HP units (wall the aggro)
        walls = [c for c in card_db['units'].values() if c.get('hp', 0) >= 7]

        # Board wipes
        wipes = [c for c in card_db['events'].values()
                if 'all units' in c.get('abilities', '').lower()
                and 'damage' in c.get('abilities', '').lower()]

        # Lifegain
        healing = [c for c in card_db['units'].values()
                  if 'heal' in c.get('abilities', '').lower()]

        tech_cards.extend(walls + wipes + healing)
        return tech_cards
```

#### B. Anti-Ramp Tech
Cards that punish expensive units or resource generation:

```python
def find_anti_ramp(card_db):
    """Find cards that counter ramp strategies."""

    # Resource denial
    resource_hate = [c for c in card_db['events'].values()
                     if 'exhaust' in c.get('abilities', '').lower()
                     and 'resource' in c.get('abilities', '').lower()]

    # Fast pressure (beat them before they ramp)
    fast_threats = [c for c in card_db['units'].values()
                    if c.get('cost', 99) <= 3
                    and c.get('power', 0) >= 3]

    return {'resource_denial': resource_hate, 'fast_threats': fast_threats}
```

### 7. Discover Epic Action Setups

Find leader Epic Actions with optimal setup combos:

```python
def analyze_epic_actions(card_db):
    """Identify Epic Action enablers and payoffs."""

    epic_leaders = {}

    for leader in card_db['leaders'].values():
        if 'Epic Action' in leader.get('abilities', ''):
            # Extract Epic Action requirements
            # Find cards that enable those requirements
            # Calculate optimal turn to trigger

            epic_leaders[leader['name']] = {
                'epic_text': extract_epic_action(leader['abilities']),
                'enablers': find_enablers_for_epic(leader, card_db),
                'optimal_turn': calculate_epic_timing(leader)
            }

    return epic_leaders
```

### 8. Generate Meta-Breaking Deck Concepts

Synthesize discoveries into concrete deck ideas:

```python
def generate_meta_breaking_decks(combos, tech_cards, meta_baseline):
    """Create innovative deck concepts."""

    innovative_decks = []

    # Concept 1: Under-represented leader + hidden combo
    for leader in find_underused_leaders(meta_baseline):
        # Find combos matching leader aspects
        matching_combos = [c for c in combos
                          if aspects_match(c, leader)]

        if matching_combos:
            innovative_decks.append({
                'concept': f'{leader["name"]} Combo',
                'leader': leader['name'],
                'combo_package': matching_combos[0],
                'win_condition': describe_combo_win(matching_combos[0]),
                'meta_positioning': 'Unexplored archetype'
            })

    # Concept 2: Counter-meta build
    top_archetype = get_most_popular_archetype(meta_baseline)
    tech_package = find_best_counters(top_archetype, tech_cards)

    innovative_decks.append({
        'concept': f'Anti-{top_archetype}',
        'tech_package': tech_package,
        'win_condition': f'Punish {top_archetype} weaknesses',
        'meta_positioning': 'Counter-meta'
    })

    # Concept 3: Trait exploitation
    deepest_trait = find_deepest_trait(card_db)

    innovative_decks.append({
        'concept': f'{deepest_trait} Swarm',
        'trait': deepest_trait,
        'strategy': 'Maximize trait density for Coordinate chains',
        'meta_positioning': 'Underexplored tribe'
    })

    return innovative_decks
```

---

## Analysis Output Format

### Combo Analysis JSON Structure

```json
{
  "analysis_date": "2025-10-26",
  "meta_context": {
    "top_archetype": "Han Solo Ramp",
    "aggro_meta_share": 0.267,
    "most_used_card": "Millennium Falcon | Piece of Junk"
  },

  "hidden_combos": [
    {
      "combo_name": "REBEL Coordinate Chain",
      "cards": [
        "Card A (REBEL, 4 power)",
        "Card B (REBEL, Coordinate)",
        "Card C (REBEL, Coordinate)"
      ],
      "synergy_description": "Play Card A, then Coordinate Cards B+C at huge discount",
      "power_level": 8.5,
      "meta_representation": 0.02,
      "why_underplayed": "Requires 3-card setup"
    }
  ],

  "cost_cheating": [
    {
      "type": "Ramp Package",
      "cards": ["Tech", "Millennium Falcon", "U-Wing"],
      "average_acceleration": "+2 resources by turn 3",
      "payoff_cards": ["6+ cost units"],
      "meta_usage": 0.45
    }
  ],

  "keyword_synergies": [
    {
      "keyword": "Ambush",
      "combo_cards": ["Unit with Ambush", "ETB trigger unit"],
      "synergy": "Ambush timing + ETB creates tempo swing",
      "power_level": 7.0
    }
  ],

  "counter_meta_tech": [
    {
      "targets": "Aggro decks (26.7% of meta)",
      "tech_cards": [
        "High HP Sentinel units",
        "Board wipe events"
      ],
      "inclusion_rate": 0.12,
      "expected_impact": "High - directly counters 25%+ of field"
    }
  ],

  "underused_powerful_cards": [
    {
      "name": "Card Name",
      "cost": 4,
      "type": "Unit",
      "power_level": 8.0,
      "meta_usage": 0.03,
      "why_powerful": "Efficient stats + unique ability",
      "why_underused": "Wrong aspects for popular leaders"
    }
  ],

  "innovative_deck_concepts": [
    {
      "concept_name": "FORCE Tribal Aggro",
      "leader": "Underused Leader",
      "base": "Matching Base",
      "core_combo": ["Combo package"],
      "win_condition": "Fast pressure + trait synergy",
      "meta_positioning": "Beats Ramp, even vs Midrange, loses to Control",
      "innovation_score": 9.0,
      "predicted_power": 7.5
    }
  ]
}
```

---

## Discovery Script Template

Create `scripts/discover_combos.py`:

```bash
python3 scripts/discover_combos.py
```

**Script workflow:**
1. Build complete card database with all attributes
2. Load tournament meta baseline
3. Run combo discovery algorithms
4. Score combos by power level and novelty
5. Generate meta-breaking deck concepts
6. Output `data/raw/tournaments/combo_analysis.json`

---

## Output Files

| File | Location | Description |
|------|----------|-------------|
| `combo_analysis.json` | `data/raw/tournaments/` | Complete combo discovery results |
| `underused_cards.json` | `data/raw/tournaments/` | Cards with <5% meta usage but high power (optional) |

---

## Success Criteria

✅ Complete card database built with traits, keywords, abilities
✅ 10+ hidden combos identified with <5% meta representation
✅ Cost-cheating strategies documented
✅ Keyword synergies (Ambush, Coordinate, Restore) mapped
✅ Counter-meta tech identified for popular archetypes
✅ 3-5 innovative deck concepts generated
✅ Power levels and meta positioning calculated
✅ `combo_analysis.json` created with AI recommendations

---

## Innovation Scoring Rubric

Rate deck concepts on:

| Criterion | Weight | Scale |
|-----------|--------|-------|
| **Novelty** | 30% | How different from meta? (1-10) |
| **Power Level** | 40% | How strong in goldfish? (1-10) |
| **Meta Positioning** | 20% | How well positioned vs top decks? (1-10) |
| **Consistency** | 10% | Can it execute gameplan reliably? (1-10) |

**Innovation Score = Σ(criterion × weight)**

Decks with Innovation Score ≥ 8.0 are "meta-breaking candidates"

---

## Example Discoveries

### Hidden Combo Example
```
Combo: "Free Unit Chain"
Cards:
  - Card A: "When this unit enters play, you may play a VEHICLE unit for free"
  - Card B: 6-cost VEHICLE with "When Played: Draw 2 cards"

Meta Usage: Card A (3%), Card B (1%)
Power Level: 9.0
Why It Works: Turn 4 play Card A (4 cost) + free Card B (6 cost) = 10 cost value
Why Underplayed: Requires specific aspect combination (Cunning + Command)
```

### Counter-Meta Example
```
Tech Package: "Anti-Ramp"
Target: Han Solo Ramp (7.7% of meta)
Cards:
  - Resource disruption event (destroy resource)
  - Fast 3-cost 4/4 unit (pressure before ramp)
  - Hand disruption (discard payoff)

Meta Usage: Combined <2%
Expected Impact: Forces ramp decks to play fair
```

---

## Next Steps
Proceed to **05-analyze-tournament-data.md** (renumbered) to combine tournament meta analysis with combo discoveries for comprehensive meta documentation.
