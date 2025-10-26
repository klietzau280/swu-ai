# AI Deck Building Context for Star Wars Unlimited

## Purpose
This document provides an overview of all competitive data and deckbuilding resources available for AI-powered deck generation in Star Wars Unlimited.

**Last Updated**: 2025-10-26
**Data Source**: 200 tournament decklists from melee.gg + comprehensive card database

---

## Quick Reference

### Core Documents for AI Deck Generation

1. **swu-deckbuilding-principles.md** - Start here for deck construction rules
   - Mana curve guidelines (optimal: 2-3 cost peak)
   - Aspect penalty system (avoid 2+ off-aspect icons)
   - Card type distribution (30-38 units, 8-14 events, 2-6 upgrades)
   - Archetype-specific principles (aggro, midrange, control, ramp)

2. **swu-competitive-archetypes.md** - Proven tournament strategies
   - 9 competitive archetypes with win rates
   - Core card packages (8-18 cards per archetype)
   - Matchup analysis and tier rankings
   - Innovation opportunities

3. **swu-leader-base-guide.md** - Leader/base pairing strategies
   - Top 10 competitive pairings with prevalence data
   - Aspect combination analysis
   - Pairing selection guidelines
   - Deck building checklists by pairing type

### Supporting Game Rules

4. **swu-fundamentals.md** - Core game mechanics
5. **swu-card-types.md** - Card categories and characteristics
6. **swu-deck-resources-aspects.md** - Aspect system deep dive
7. **swu-abilities-system.md** - Ability types and resolution
8. **swu-keywords-complete.md** - All keyword abilities
9. **swu-combat-system.md** - Combat and damage rules

### Card Database

10. **Set Files** (sor.md, shd.md, twi.md, jtl.md, lof.md, sec.md)
    - Complete card lists with stats
    - Organized by type (Leaders, Bases, Units, Events, Upgrades)
    - Sorted by cost for easy curve analysis

---

## Competitive Data Summary

### Dataset Statistics
- **Total Decklists Analyzed**: 200
- **Unique Archetypes**: 20+ distinct leader/base pairings
- **Card Pool Coverage**: 50+ cards with 20%+ inclusion rate
- **Aspect Distribution**: All 6 aspects represented

### Top 5 Most Common Cards
1. **Confiscate** - 75 decks (37.5%) - Universal removal
2. **Hotshot DL-44 Blaster** - 66 decks (33.0%) - Efficient removal
3. **Anakin Skywalker | Champion of Mortis** - 65 decks (32.5%) - Heroism staple (UNIT)
4. **Secretive Sage** - 64 decks (32.0%) - Card advantage
5. **Cassian Andor | Rebellions Are Built On Hope** - 64 decks (32.0%) - Heroism support

### Top 5 Archetypes by Prevalence
1. **Boba Fett / Boba Fett** (Villainy/Aggression) - 9 decks (4.5%)
2. **Sabine Wren / Sabine Wren** (Heroism/Cunning) - 6 decks (3.0%)
3. **Gar Saxon / Gar Saxon** (Villainy/Aggression) - 5 decks (2.5%)
4. **Cad Bane / Cad Bane** (Cunning/Villainy) - 4 decks (2.0%)
5. **Emperor Palpatine / Maul** (Villainy/Aggression) - 4 decks (2.0%)

---

## AI Deck Generation Workflow

### Step 1: Choose Archetype Strategy
From `swu-competitive-archetypes.md`:
- Aggro: Fast damage, low curve (avg 2.5-3.0)
- Midrange: Balanced, efficient (avg 3.0-3.5)
- Control: Removal-heavy, high curve (avg 3.5-4.0)
- Ramp: Resource acceleration, big threats

### Step 2: Select Leader/Base Pairing
From `swu-leader-base-guide.md`:
- Match aspects to strategy (Villainy/Aggression for aggro, etc.)
- Ensure 2-3 total aspects for flexibility
- Check competitive viability (Tier 1-2 pairings recommended)

### Step 3: Include Core Package
From archetype data in `swu-competitive-archetypes.md`:
- 8-15 cards that define the archetype
- 50%+ inclusion rate in successful decks
- Synergistic cards that work together

### Step 4: Fill Curve
From `swu-deckbuilding-principles.md`:
- 0 cost: 2-4 cards
- 1 cost: 4-6 cards
- 2 cost: 8-12 cards (CRITICAL)
- 3 cost: 10-14 cards (MOST IMPORTANT)
- 4 cost: 6-10 cards
- 5 cost: 4-6 cards
- 6+ cost: 2-4 cards

### Step 5: Add Removal/Answers
Universal includes (8-12 cards):
- 2-3x Confiscate (upgrade removal)
- 2-3x Hotshot DL-44 Blaster (unit removal)
- 3-6x Aspect-specific removal (Power of the Dark Side, Surprise Strike, etc.)

### Step 6: Balance Arenas
- 15-22 Ground units (30-44%)
- 12-18 Space units (24-36%)
- Avoid over-commitment to one arena

### Step 7: Verify Aspects
- 90%+ cards match leader/base aspects
- Maximum 0-5 cards with 1 off-aspect icon
- NO cards with 2+ off-aspect icons (too expensive)

### Step 8: Final Checks
From `swu-deckbuilding-principles.md` checklist:
- Exactly 50-53 cards
- Clear win condition
- Consistent gameplan
- Proper curve distribution
- Arena balance maintained

---

## Common AI Pitfalls to Avoid

### ❌ Critical Errors
1. **Aspect Penalty Overload**
   - Including cards with 2+ off-aspect icons
   - Results in unplayable cards (cost +4 or +6 resources)

2. **Curve Disasters**
   - Too many 5-6 cost cards
   - Not enough 2-3 cost cards
   - Results in awkward early turns

3. **No Win Condition**
   - All removal, no threats
   - No clear path to victory

4. **Inconsistent Strategy**
   - Mix of aggro and control cards
   - Cards that don't support each other

### ✅ Success Patterns
1. **Coherent Gameplan**
   - Every card advances the strategy
   - Clear early/mid/late game plan

2. **Mana Efficiency**
   - Ability to spend all resources each turn
   - Multiple play options at each cost

3. **Aspect Discipline**
   - 45-47 cards perfectly in-aspect
   - 3-5 cards with 1-icon penalty (if necessary)

4. **Proven Core**
   - 8-15 cards from competitive data
   - Known synergies and packages

---

## Example AI Generation Process

**Input**: Generate a Heroism/Command midrange deck

**Step 1**: Choose archetype
- Archetype: Vigilance/Command Control (from swu-competitive-archetypes.md)

**Step 2**: Select pairing
- Leader: Cassian Andor, Dedicated to the Rebellion (SOR - Aggression, Heroism)
- Base: Echo Base, Hoth (Command)
- Aspects: Aggression + Heroism + Command (3 aspects, good flexibility)

**Step 3**: Core package (12 cards)
```
3x Cassian Andor | Rebellions Are Built On Hope (unit)
3x Anakin Skywalker | Champion of Mortis (unit)
3x Secretive Sage (unit)
3x Resupply (event)
```

**Step 4**: Fill curve
```
1 cost: 4 cards (cheap units, tricks)
2 cost: 10 cards (Secretive Sage, removal, units)
3 cost: 12 cards (Cassian, core threats)
4 cost: 8 cards (mid-game threats)
5 cost: 5 cards (large threats)
6 cost: 3 cards (finishers)
```

**Step 5**: Add removal (10 cards)
```
3x Confiscate
3x Hotshot DL-44 Blaster
2x Surprise Strike
2x Waylay
```

**Step 6**: Balance arenas
- 18 Ground units
- 15 Space units
- Good balance maintained

**Step 7**: Verify aspects
- 47 cards in Aggression/Heroism/Command
- 3 cards with 1-icon penalty (acceptable)
- 0 cards with 2+ icon penalty ✓

**Step 8**: Final deck
- 50 cards total ✓
- Clear win condition: tempo advantage + large threats ✓
- Smooth curve ✓
- Win condition: Control board, deploy threats, pressure base ✓

---

## Data Files for Programmatic Access

### JSON Analysis Files
Located in `data/raw/tournaments/`:
- **archetypes.json** - Top archetypes with counts
- **card_frequency.json** - Card inclusion rates
- **archetype_cores.json** - Core packages by archetype
- **tournament_decks_[timestamp].json** - Raw decklist data

### Card Database Files
Located in `data/raw/`:
- **sor.json**, **shd.json**, **twi.json**, **jtl.json**, **lof.json**, **sec.json**
- Complete card data from SWU-DB API

---

## Cross-References

### For Deck Construction
1. Start: `swu-deckbuilding-principles.md`
2. Choose archetype: `swu-competitive-archetypes.md`
3. Select pairing: `swu-leader-base-guide.md`
4. Verify rules: `swu-fundamentals.md`, `swu-deck-resources-aspects.md`

### For Card Evaluation
1. Search cards: `sor.md`, `shd.md`, `twi.md`, `jtl.md`, `lof.md`, `sec.md`
2. Check keywords: `swu-keywords-complete.md`
3. Verify abilities: `swu-abilities-system.md`

### For Strategy Development
1. Review archetypes: `swu-competitive-archetypes.md`
2. Study pairings: `swu-leader-base-guide.md`
3. Analyze data: `data/raw/tournaments/*.json`

---

## Updating This Context

### To Refresh Competitive Data

1. **Scrape new decklists:**
   ```bash
   curl -s "https://www.swu-competitivehub.com/decklists/" | \
     grep -oP 'https://melee\.gg/Decklist/View/[a-f0-9-]+' | \
     sort -u > data/raw/tournaments/melee_urls.txt
   
   ./scripts/scrape_with_curl.sh
   ```

2. **Analyze new data:**
   ```bash
   python3 scripts/analyze_decks.py data/raw/tournaments/tournament_decks_*.json
   ```

3. **Update documents:**
   - Review analysis output
   - Update archetype prevalence in `swu-competitive-archetypes.md`
   - Update pairing data in `swu-leader-base-guide.md`
   - Update staple cards in `swu-deckbuilding-principles.md`

### To Add New Set Cards

1. **Fetch card data:**
   ```bash
   curl -s "https://api.swu-db.com/cards/[set]" > data/raw/[set].json
   ```

2. **Format to markdown:**
   ```bash
   python3 scripts/format_cards.py
   ```

3. **Update context:**
   - Add new set to card database list
   - Review for new archetypes or strategies

---

**This context package provides everything needed for AI-powered deck generation in Star Wars Unlimited, grounded in real competitive data and comprehensive game rules.**
