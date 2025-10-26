# Star Wars Unlimited - Quick Reference

## Overview
This document provides quick-lookup tables, checklists, and summaries for all major Star Wars Unlimited rules. Use this for fast reference during gameplay.

---

## Setup Checklist

- [ ] Each player reveals base and leader
- [ ] Randomly determine who goes first (they get initiative counter, ready)
- [ ] Set aside all tokens (both players share)
- [ ] Each player places base in base zone
- [ ] Each player places leader in base zone (Leader side faceup)
- [ ] Each player shuffles their 50-card deck
- [ ] Each player draws 6 cards
- [ ] **Mulligan** (optional, player going second first, then player going first)
- [ ] **Starting resources**: Player going second places up to 3, then player going first places up to 3 (facedown, exhausted)
- [ ] Begin Round 1 Action phase (player with initiative acts first)

---

## Round Structure

### Action Phase
1. Player with initiative is active first
2. Active player takes one of five actions
3. Other player becomes active
4. Repeat until both players pass consecutively

### Regroup Phase
1. Defeat units with 0 HP
2. Ready all cards (simultaneously)
3. Resource step (player with initiative first, then other player; each may place 1 resource)
4. Draw 2 cards (simultaneously; if unable, take 1 damage per card not drawn)
5. End of round triggers resolve
6. Next round begins

---

## The Five Actions

| Action | Requirements | Effects |
|--------|-------------|---------|
| **Play a Card** | Card in hand, can pay cost + aspect penalty | Card enters play or resolves (events) |
| **Attack With a Unit** | Control a ready unit | Exhaust unit, declare target, resolve attack |
| **Use an Action Ability** | Control card with action ability | Pay costs, resolve effect |
| **Take the Initiative** | Opponent has ready initiative counter | Take and exhaust counter, immediately pass |
| **Pass** | None | Do nothing; if both pass consecutively, phase ends |

---

## Attack Sequence (Quick)

1. Declare attacker (exhaust)
2. Declare target (ground→ground/base, space→space/base)
3. Check Sentinel (redirect to Sentinel if attacking base)
4. "When Attacking" abilities trigger and resolve
5. Defender declared
6. "When Attacked" abilities trigger and resolve
7. Deal combat damage (simultaneous if unit vs unit)
8. Apply Overwhelm (if attacker has it and attacked unit)
9. "On Attack" abilities trigger and resolve
10. Game state check
11. Attack complete

---

## Aspect Penalty Calculation

**Formula**: For each aspect icon on the card NOT provided by your base + leader, pay +1 resource.

**Example**:
- Base: Aggression (▲)
- Leader: Aggression (▲) + Cunning (●)
- Card: Aggression (▲) + Vigilance (■)
- Penalty: Vigilance not provided = +1

---

## Keywords Quick Reference

| Keyword | Type | Effect Summary |
|---------|------|----------------|
| **Ambush** | Action | Play as free action after opponent acts |
| **Bounty X** | Triggered | When defeated, defeater gains X resources |
| **Coordinate** | Action | Exhaust friendly unit with shared trait to reduce cost by its power |
| **Grit** | Constant | Can attack units while exhausted (not bases) |
| **Overwhelm** | Constant | Excess damage to units dealt to enemy base |
| **Piloting** | Action | May play as upgrade on friendly VEHICLE |
| **Raid X** | Triggered | On Attack: If played card this phase, deal X damage to defending base |
| **Restore X** | Constant | Grants "Action: Heal X damage from a base" |
| **Saboteur** | Action | Defeat ready resource to reduce cost by 1 |
| **Sentinel** | Constant | Must be attacked before base or non-Sentinel units |
| **Shielded X** | Constant | Enters play with X Shield tokens |
| **Smuggle** | Action | As a resource, play this card for free (action) |

---

## Card Type Summary

| Card Type | Enters Play? | Zone When Played | Special Rules |
|-----------|--------------|------------------|---------------|
| **Unit** | Yes | Ground or Space Arena (exhausted) | Attacks, can be attacked |
| **Upgrade** | Yes | Attached to unit | Modifies unit power/HP |
| **Event** | No | Discard pile (directly) | Resolves ability, never in play |
| **Base** | Starts in play | Base zone | Losing base = lose game |
| **Leader** | Starts in play | Base zone → Arena (when deployed) | Can be deployed as Leader Unit |

---

## Token Reference

| Token | Type | Stats/Modifiers | Notes |
|-------|------|-----------------|-------|
| **Experience** | Upgrade | +1/+1 | LEARNED trait |
| **Shield** | Upgrade | +0/+0 | Prevents 1 instance of damage, then defeated |
| **Battle Droid** | Unit (Ground) | 1/1 | SEPARATIST, DROID, TROOPER, Villainy |
| **Clone Trooper** | Unit (Ground) | 2/2 | REPUBLIC, CLONE, TROOPER, Heroism |
| **TIE Fighter** | Unit (Space) | 1/1 | VEHICLE, FIGHTER, Villainy |
| **X-Wing** | Unit (Space) | 2/2 | VEHICLE, FIGHTER, Heroism |
| **Force** | Special | N/A | Base zone only, 1 per player |

---

## Damage and Defeat Quick Rules

- **Damage accumulates** on cards (place counters/dice)
- **Remaining HP** = Printed HP - Damage
- **Unit defeated** when remaining HP ≤ 0
- **Base defeated** when remaining HP ≤ 0 (owner loses game)
- **Combat damage** dealt simultaneously (unit vs unit)
- **Shield tokens** prevent one instance (amount doesn't matter)
- **Overwhelm**: Excess damage to base (only when attacking units)
- **Healing** cannot exceed printed HP

---

## Zone Quick Reference

### In-Play Zones
- **Base Zone**: Base, leader, Force token
- **Ground Arena**: Ground units (shared)
- **Space Arena**: Space units (shared)
- **Resource Zone**: Resources (facedown, exhausted when played)

### Out-of-Play Zones
- **Deck**: Facedown draw pile
- **Hand**: Cards in hand (hidden from opponent)
- **Discard Pile**: Defeated units, played events, discarded cards

---

## Priority Rules (Ability Queue)

1. Active player resolves all their triggered abilities first (in chosen order)
2. Non-active player resolves all their triggered abilities second (in chosen order)
3. If new abilities trigger during resolution, add to queue and repeat

---

## Game State Maintenance (After Actions/Queue)

Resolve in this order:
1. **Base defeat check**: 0 HP base = owner loses
2. **Uniqueness check**: Defeat duplicate unique cards (controller chooses which to keep)
3. **Unattached upgrade check**: Defeat unattached upgrades
4. **Captured unit check**: Free captured units if captor left play
5. **Zero HP check**: Defeat units with 0 HP

---

## Common Timing Windows

| Event | When Abilities Trigger |
|-------|------------------------|
| Play a card | "When Played" (after entering play) |
| Attack declared | "When this unit attacks" |
| Defender declared | "When this unit is attacked" |
| Combat damage dealt | "On Attack" (after damage) |
| Unit defeated | "When Defeated" (after moving to discard) |
| Phase ends | "At the end of this phase" |
| Round ends | "At the end of this round" |

---

## Golden Rules Quick Reference

1. **Card text overrides rules** (unless specifically stated)
2. **Do as much as you can** (partial resolution is OK)
3. **Can't overrides can** (restrictions beat permissions)
   - **Exceptions**: Sentinel overrides "can't be attacked"; Unpreventable damage overrides "can't be damaged"
4. **Ownership never changes** (controller can change)
5. **Aspect penalty** based on **original** printed cost (not reduced cost)

---

## Resource and Cost Checklist

### Paying for a Card
1. Start with printed cost
2. Add/subtract cost modifiers
3. Cost cannot go below 0
4. Calculate aspect penalty (based on original cost)
5. Pay: (Modified cost) + (Aspect penalty)

### Example Calculation
- Card: 5 cost, Vigilance + Aggression aspects
- You have: Vigilance from base/leader
- Cost modifier: -2 (ability reduces cost)
- Final cost: 5 - 2 = 3
- Aspect penalty: Aggression not provided = +1
- Total to pay: 3 + 1 = 4 resources

---

## Common Mistakes to Avoid

| Mistake | Correct Rule |
|---------|--------------|
| Events enter play | Events go directly to discard (never in play) |
| Resources provide aspects | Only base and leader provide aspects |
| Base deals damage back | Bases never deal combat damage |
| Overwhelm when attacking base | Overwhelm only when attacking units |
| Grit attacks bases | Grit only allows attacking units while exhausted |
| Shield absorbs amount | Shield prevents one instance (regardless of amount) |
| Aspect penalty on reduced cost | Aspect penalty based on original cost |
| Multiple Sentinels stack | Non-numbered keywords don't stack |

---

## Quick Combat Formulas

### Combat Damage (Unit vs Unit)
- Both units deal damage equal to their power simultaneously
- Check for defeat after damage

### Overwhelm Calculation
- **Excess** = Attacker Power - Defender Remaining HP (before damage)
- If excess > 0: Deal excess to enemy base
- Only applies when attacking units, not bases

### Raid Damage
- On Attack (after combat damage)
- If you played another card this phase: Deal X to defending base
- Regardless of what you attacked (unit or base)

---

## Deck Construction Quick Rules

- **Size**: 50+ cards (plus 1 base, 1 leader)
- **Copies**: Maximum 3 per card name
- **Aspects**: Cards must match base or leader aspects (or have no aspects)
- **Unique cards**: Max 3 in deck, max 1 in play per player

---

## Frequently Referenced Values

| Item | Value |
|------|-------|
| Starting hand size | 6 cards |
| Starting resources (setup) | Up to 3 (optional) |
| Cards drawn per Regroup | 2 cards |
| Resources placed per Regroup | 1 (optional) |
| Initiative counter positions | Ready / Exhausted |
| Maximum hand size | None |
| Maximum upgrades per unit | None |

---

## Win Conditions

1. **Defeat enemy base** (reduce to 0 HP)
2. **Opponent decks out** (cannot draw, base takes damage and is defeated)
3. **Opponent concedes**

---

## Leader Transitions

### Leader → Leader Unit (Deploy)
- Use Epic Action or other ability
- Flip to Leader Unit side
- Move to arena, ready
- Sides swap simultaneously (aspects provided continuously)

### Leader Unit → Leader (Defeated)
- Flip to Leader side
- Move to base zone, exhausted
- Sides swap simultaneously
- Mark Epic Action if used (cannot use again)

---

## "When" vs "On" Triggers

| Phrase | Timing |
|--------|--------|
| "When this unit attacks" | Before defender declared |
| "When this unit is attacked" | After defender declared, before damage |
| "On Attack" | After combat damage |
| "When Played" | When card enters play (after paying cost) |
| "When Defeated" | When card moves to discard/base zone |

---

## Ability Type Quick Guide

| Type | When Used | Examples |
|------|-----------|----------|
| **Action** | Your turn, as your action | "Action: Draw a card" |
| **Epic Action** | Your turn, once per game | "Epic Action: Deploy this leader" |
| **Constant** | Always active (no activation) | "This unit gets +2/+2" |
| **Triggered** | Automatically when condition met | "When Played: Draw a card" |

---

## Upgrade Modifier Examples

| Notation | Meaning |
|----------|---------|
| +2/+2 | +2 power, +2 HP |
| +3/+0 | +3 power, no HP change |
| +0/+3 | No power change, +3 HP |
| -1/+2 | -1 power, +2 HP |

---

## Open vs Hidden Information

### Open (Both Players Can Know)
- Number of cards in hand/deck/discard
- Contents of discard piles
- Attributes of cards in play
- Number of resources (ready/exhausted count)
- Reverse side of leaders
- Captured card identities

### Hidden (Opponent Cannot Know)
- Cards in hand (identity)
- Cards in deck (identity and order)
- Specific identity of facedown resources

---

## Keywords by Category

### Action Keywords (Play Modifications)
- Ambush, Coordinate, Piloting, Saboteur, Smuggle

### Constant Keywords (Always Active)
- Grit, Overwhelm, Restore, Sentinel, Shielded

### Triggered Keywords (Auto-Trigger)
- Bounty, Raid

---

## Cross-Reference Map

| Topic | Document |
|-------|----------|
| Golden rules, ownership, zones | `swu-fundamentals.md` |
| Base, Event, Leader, Unit, Upgrade, Tokens | `swu-card-types.md` |
| Deck building, resources, aspects | `swu-deck-resources-aspects.md` |
| Setup, rounds, phases | `swu-setup-and-game-flow.md` |
| 5 action types (detailed steps) | `swu-actions-detailed.md` |
| Action, Constant, Event, Triggered abilities | `swu-abilities-system.md` |
| All keywords (complete rules) | `swu-keywords-complete.md` |
| Attack sequence, combat damage, Overwhelm | `swu-combat-system.md` |
| Lasting, delayed, replacement effects | `swu-effects-and-modifiers.md` |
| Damage, healing, defeat | `swu-damage-and-defeat.md` |
| All zones, entering/leaving play | `swu-zones-and-movement.md` |
| Attachment rules, modifiers | `swu-upgrades-attachments.md` |
| Edge cases, complex interactions | `swu-advanced-rules.md` |
| Trigger order, nested abilities, priority | `swu-timing-and-priority.md` |

---

## Quick Rules Lookup

### Can I...?
- **Play multiple cards per turn?** No (playing a card is your action)
- **Attack multiple times per turn?** No (attacking is your action)
- **Attack with exhausted units?** Only if they have Grit (and only attacking units, not bases)
- **Attack space units with ground units?** No (must be same arena)
- **Play an event and get it back?** No (events go to discard, unless ability returns it)
- **Play cards during Regroup?** No (only during Action phase)
- **Play cards on opponent's turn?** Only with Ambush
- **Look at my facedown resources?** Yes (you own them)
- **Look at opponent's facedown resources?** No (hidden information)
- **Mulligan multiple times?** No (once per player, only during setup)
- **Place multiple resources per Regroup?** No (max 1, optional)
- **Heal a base above its printed HP?** No (maximum HP is printed value)
- **Control multiple copies of a unique unit?** No (choose one, defeat others)

### What happens if...?
- **My deck is empty and I draw?** Take 1 damage to base per card not drawn
- **My base reaches 0 HP?** You immediately lose the game
- **A unit reaches 0 HP?** Defeated immediately (game state check)
- **My Leader Unit is defeated?** Flip to Leader side, move to base zone exhausted
- **An upgrade's attached unit leaves play?** Upgrade is defeated
- **I can't pay a cost?** You cannot take that action/use that ability
- **Both bases would be defeated simultaneously?** Active player loses first, opponent wins
- **A unit becomes ineligible for an attached upgrade?** Upgrade stays attached (eligibility only checked when attaching)

---

## That's Everything!

This completes the quick reference guide. For detailed rules on any topic, refer to the specific document listed in the cross-reference map above.

**Happy playing!**
