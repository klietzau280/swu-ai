# Star Wars Unlimited - Deckbuilding Principles

## Overview
This document outlines competitive deckbuilding principles derived from tournament-winning decklists. Use these guidelines for AI-powered deck generation to create viable, synergistic decks.

---

## Core Deckbuilding Rules

### Deck Size
- **Minimum**: 50 cards (not including leader and base)
- **Recommended**: 50-53 cards for consistency
- **Maximum**: No hard maximum, but larger decks reduce consistency

### Leader and Base Selection
- Exactly **1 leader** (double-sided card)
- Exactly **1 base** (double-sided card)
- Leader and base provide **aspects** for your deck
- **Critical Rule**: Cards with aspects not provided by your leader/base cost **+2 resources per aspect icon**

---

## Aspect System and Penalties

### The Six Aspects
1. **Vigilance** (✦) - Defensive, control-oriented
2. **Command** (⬢) - Strategic, support-focused
3. **Aggression** (⚔) - Offensive, damage-based
4. **Cunning** (◆) - Trickery, cost reduction
5. **Villainy** (●) - Dark side, disruption
6. **Heroism** (✧) - Light side, protection

### Aspect Penalty System
- Each card has **aspect icons** (0-3 icons, can be mixed)
- Icons not matching your leader/base add **+2 resources per icon** to casting cost
- **Example**: A card with 2 Aggression icons costs +4 resources if your leader doesn't provide Aggression

### Optimal Aspect Management
**From competitive data:**
- **90%+ of cards** should match your leader/base aspects (no penalty)
- **0-5 cards** may be "splashed" with 1 off-aspect icon (only if extremely powerful)
- **Avoid** cards with 2+ off-aspect icons unless they're game-winning

---

## Mana Curve Principles

### Ideal Cost Distribution (50-card deck)
Based on competitive analysis:

```
0 cost:  2-4 cards   (4-8%)    - Free plays, cycle effects
1 cost:  4-6 cards   (8-12%)   - Early units, cheap events
2 cost:  8-12 cards  (16-24%)  - Most important curve slot
3 cost:  10-14 cards (20-28%)  - Core of your deck
4 cost:  6-10 cards  (12-20%)  - Mid-game threats
5 cost:  4-6 cards   (8-12%)   - Strong finishers
6 cost:  2-4 cards   (4-8%)    - Top-end threats
7+ cost: 0-2 cards   (0-4%)    - Only game-enders
```

### Curve Adjustments by Strategy
- **Aggro**: Peak at 2-3 cost, few 5+ cards
- **Midrange**: Smooth curve, peak at 3-4 cost
- **Control**: Higher average, more 4-6 cost cards
- **Ramp**: Can include more 5-7 cost if you have cost reduction

---

## Card Type Distribution

### Typical Competitive Ratio (50-card deck)
```
Units:    30-38 cards  (60-76%)  - Board presence
Events:   8-14 cards   (16-28%)  - Instant effects, removal
Upgrades: 2-6 cards    (4-12%)   - Permanent boosts
```

### Arena Balance
- **Ground Units**: 15-22 cards (30-44%)
- **Space Units**: 12-18 cards (24-36%)
- **Either Arena**: Maintain balance for flexibility
- **Don't overcommit** to one arena (vulnerability to arena-specific counters)

---

## Deck Archetypes

### 1. Aggro
**Goal**: Win quickly with early pressure

**Characteristics:**
- Low mana curve (avg 2.5-3.0)
- 35-40 units for consistent board pressure
- Cheap removal/tricks (Surprise Strike, Waylay)
- Few cards over 5 cost

**Key Principles:**
- Every card must advance your game plan
- Prioritize damage over value
- Include reach (direct damage to base)

### 2. Midrange
**Goal**: Flexible, efficient cards that dominate mid-game

**Characteristics:**
- Balanced curve (avg 3.0-3.5)
- 32-36 units
- Mix of aggressive and defensive options
- Strong 3-4 cost units as backbone

**Key Principles:**
- Tempo efficiency (maximize resources)
- Card advantage engines
- Flexible answers (removal, tricks)

### 3. Control
**Goal**: Survive early, dominate late game

**Characteristics:**
- Higher curve (avg 3.5-4.0)
- 28-32 units
- 12-16 events (removal, draw, heal)
- Large finishers (6-7 cost)

**Key Principles:**
- Board clears and efficient removal
- Card draw engines
- Life gain/base protection
- Win conditions that close game quickly

### 4. Ramp
**Goal**: Accelerate resources, play big threats early

**Characteristics:**
- Resource generation cards
- High-impact 5-7 cost units
- Card draw to find threats
- Protection for early game

**Key Principles:**
- 6-10 ramp cards (play extra resources)
- Big payoffs (expensive bombs)
- Don't over-ramp (still need threats)

---

## Card Selection Principles

### The 80/20 Rule
Competitive decks consist of:
- **20-30 "staple" cards** (auto-includes for your archetype/aspects)
- **20-30 "flex" cards** (meta calls, personal preferences, synergies)

### Staple Cards (Must-Haves)
These appear in 50%+ of decks using their aspects:

**Universal (all aspects):**
- Hotshot DL-44 Blaster (efficient removal)
- Confiscate (answer to problem upgrades)

**By Aspect** (from competitive data):
- **Vigilance/Heroism**: Anakin Skywalker | Champion of Mortis, Blue Leader | Scarif Air Support
- **Command**: Tech | Source of Insight, Poe Dameron | Quick to Improvise
- **Aggression**: Krayt Dragon, Devastator | Hunting the Rebellion
- **Cunning**: Waylay, Bamboozle, Resupply
- **Villainy**: Power of the Dark Side, Rival's Fall, Ruthless Raider

### Synergy Packages
Competitive decks include **8-15 card "cores"** that synergize:

**Example - Cunning/Heroism Ramp:**
- 3x Tech | Source of Insight
- 3x Chewbacca | Faithful First Mate
- 3x Millennium Falcon | Piece of Junk
- 2-3x Resupply
- 2-3x Bamboozle

**Example - Force Synergy:**
- 3x Luke Skywalker | Jedi Knight
- 3x Force Throw
- 2-3x Yoda | Old Master
- 2-3x Secretive Sage
- 2-3x Fell the Dragon

### Card Evaluation Framework

When evaluating cards, ask:

1. **Does it match my aspects?** (Avoid penalties)
2. **Does it fit my curve?** (Fill gaps, don't over-stack)
3. **Does it synergize with my core?** (Package coherence)
4. **Is it mana-efficient?** (Stats/effect vs cost)
5. **Does it answer threats?** (Removal, protection)
6. **Does it advance my win condition?** (Pressure base or control board)

### Rate Limiting
- **Max 3 copies** of any non-unique card
- **Max 1 copy** of unique cards (name + subtitle)
- Balance between consistency (3-ofs) and flexibility (1-2-ofs)

**Competitive Pattern:**
- **3 copies**: Core synergy pieces, best removal
- **2 copies**: Good cards, situational staples
- **1 copy**: Tech choices, legends, niche answers

---

## Common Deckbuilding Mistakes

### 1. Aspect Penalty Abuse
❌ **Wrong**: Including powerful cards with 2+ off-aspect icons
✅ **Right**: Stay in-aspect or use only 1-icon splashes

### 2. Curve Disasters
❌ **Wrong**: Too many 5-6 cost cards, nothing to play early
✅ **Right**: Peak at 2-3 cost with smooth distribution

### 3. No Win Condition
❌ **Wrong**: All removal and draw, no threats
✅ **Right**: Clear path to victory (damage base, overwhelm board)

### 4. Inconsistent Gameplan
❌ **Wrong**: Half aggro cards, half control cards
✅ **Right**: Coherent strategy, every card supports the plan

### 5. Ignoring Arena Balance
❌ **Wrong**: 5 space units, 35 ground units
✅ **Right**: 15-22 ground, 12-18 space for flexibility

---

## Advanced Deckbuilding Concepts

### Metagame Adaptation
- **Meta calls**: Include specific answers to popular decks
- **Tech cards**: 1-2 cards that counter specific strategies
- **Flex slots**: 3-5 cards you swap based on expected opponents

### Sequencing Awareness
Build your deck to enable strong sequences:
- Turn 1: Play unit or pass
- Turn 2: 2-drop or two 1-drops
- Turn 3: 3-drop + 1-drop, or strong 3-drop
- Turn 4+: Efficient use of all resources

### Resource Planning
- **Early game (turns 1-3)**: Have 6-10 cards you can play
- **Mid game (turns 4-6)**: Multiple options each turn
- **Late game (turns 7+)**: Big plays or multiple threats per turn

---

## Checklist for AI Deck Generation

Before finalizing a deck, verify:

- [ ] Exactly 50-53 cards
- [ ] Exactly 1 leader, 1 base
- [ ] 90%+ cards match leader/base aspects
- [ ] Mana curve peaks at 2-3 cost
- [ ] 30-38 units for board presence
- [ ] 15-22 ground, 12-18 space units
- [ ] 8-15 card synergy core included
- [ ] Win condition clearly identifiable
- [ ] Removal and answers (8-12 cards)
- [ ] No more than 3 copies of non-unique cards
- [ ] Only 1 copy of unique cards

---

## Example Deck Analysis

**Archetype**: Cunning/Heroism Ramp (Han Solo, Audacious Smuggler / Chopper Base, Atollon)

**Strategy**: Generate extra resources, play expensive threats ahead of curve

**Note**: Han Solo provides Cunning + Heroism aspects; Chopper Base provides Cunning aspect for consistency

**Core Package (12 cards):**
- 3x Tech | Source of Insight (ramp)
- 3x Millennium Falcon | Piece of Junk (ramp)
- 3x Chewbacca | Faithful First Mate (payoff)
- 3x Blue Leader | Scarif Air Support (payoff)

**Curve Distribution:**
- 0-1 cost: 4 cards (early plays)
- 2 cost: 10 cards (curve consistency)
- 3 cost: 12 cards (core slots)
- 4 cost: 8 cards (threats)
- 5 cost: 6 cards (big threats)
- 6+ cost: 4 cards (finishers)

**Win Condition**: Accelerate to 5-6 cost threats on turns 3-4, overwhelm with efficiency

---

## Cross-References

- **Card Database**: See `sor.md`, `shd.md`, `twi.md`, `jtl.md`, `lof.md`, `sec.md`
- **Competitive Archetypes**: See `swu-competitive-archetypes.md`
- **Leader/Base Pairings**: See `swu-leader-base-guide.md`
- **Game Rules**: See `swu-fundamentals.md`, `swu-deck-resources-aspects.md`

---

**Last Updated**: 2025-10-26
**Data Source**: 50+ competitive tournament decklists from melee.gg
