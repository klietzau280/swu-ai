# Star Wars Unlimited - Damage and Defeat

## Overview
This document covers all rules related to dealing damage, healing damage, damage prevention, and how units and bases are defeated.

---

## Damage Basics

### What is Damage?
Damage is a value dealt to a unit or base that reduces its remaining HP. Damage accumulates on cards and persists until healed or the card leaves play.

### Damage Tracking
- Place damage counters (or dice) on cards to track accumulated damage
- A card's **remaining HP** = printed HP - damage on it
- Damage does not reduce the printed HP value (it remains the same)

**Example**: A 3 HP unit with 2 damage has 1 remaining HP. Its printed HP is still 3.

---

## Sources of Damage

### Combat Damage
Damage dealt during attacks:
- Attacker deals damage equal to its power
- Defender deals damage equal to its power (if a unit)
- Dealt simultaneously when attacking units

See `swu-combat-system.md` for complete combat rules.

### Ability Damage
Damage dealt by card abilities:
- "Deal 3 damage to a unit"
- "Deal damage equal to this unit's power"
- "On Attack: Deal 2 damage to the defending base"

### Overwhelm Damage
Excess damage dealt to the enemy base when a unit with Overwhelm attacks:
- Calculated as: Attacker's power - Defender's remaining HP
- Only applies when attacking units, not bases

---

## Dealing Damage

### Step-by-Step: Dealing Damage

1. **Identify source and amount**: Determine what is dealing damage and how much
2. **Identify target**: Determine what is taking the damage
3. **Apply modifiers**: Check for increases, reductions, or replacements
4. **Deal the damage**: Place damage on the target
5. **Check for defeat**: If remaining HP reaches 0, defeat the target

### Damage Amounts
- Damage is always a **non-negative number**
- Damage cannot be negative
- If an effect would deal 0 or negative damage, no damage is dealt

### Damage to Units
When a unit takes damage:
- Place damage counters on it equal to the amount dealt
- Damage accumulates (multiple instances of damage add together)
- When damage equals or exceeds HP, the unit is defeated

**Example**: A 5 HP unit takes 3 damage. It has 2 remaining HP. Later it takes 2 more damage. It now has 0 remaining HP and is defeated.

### Damage to Bases
When a base takes damage:
- Place damage counters on it equal to the amount dealt
- Damage accumulates
- When damage equals or exceeds HP, the base is defeated (owner loses the game)

**Important**: Base defeat is checked immediately as part of game state maintenance. A player cannot take actions or resolve abilities once their base reaches 0 remaining HP.

---

## Simultaneous vs Sequential Damage

### Simultaneous Damage
Multiple instances of damage dealt at the same time (e.g., combat damage between two units):
- All damage is placed at once
- All affected cards check for defeat at the same time

**Example**: Two units in combat deal damage simultaneously. If both have enough damage to defeat each other, both are defeated.

### Sequential Damage
Multiple instances of damage dealt one at a time (e.g., an ability that deals damage multiple times):
- Each instance is resolved separately
- Check for defeat after each instance

**Example**: "Deal 2 damage to a unit. Then deal 2 damage to that unit." The first 2 damage is dealt, checked for defeat, then the second 2 damage is dealt.

---

## Damage Modification

### Increasing Damage
Some abilities increase damage:

**Example**: "Damage dealt by this unit is increased by 2."

**Resolution**:
- Calculate base damage
- Add the increase
- Deal the modified amount

**Example**: A unit with 3 power and "Damage dealt by this unit is increased by 2" deals 5 damage when attacking.

### Reducing Damage
Some abilities reduce damage:

**Example**: "Damage dealt to this unit is reduced by 1."

**Resolution**:
- Calculate base damage
- Subtract the reduction (minimum 0)
- Deal the modified amount

**Example**: 4 damage would be dealt to a unit with "Damage dealt to this unit is reduced by 1." The unit takes 3 damage instead.

### Preventing Damage
Some abilities prevent damage entirely:

**Example**: "If damage would be dealt to attached unit, prevent that damage."

**Resolution**:
- Damage would be dealt
- Prevention effect applies
- **No damage is dealt**

**Important**: Prevented damage is not dealt. This means:
- No triggers for "When this is dealt damage"
- Overwhelm does not apply (damage was prevented, not dealt)

---

## Damage Prevention and Shield Tokens

### Shield Token
Shield tokens are token upgrades that prevent damage:

**Shield Token Ability**: "If damage would be dealt to attached unit, prevent that damage. If you do, defeat a Shield token on it."

### How Shield Tokens Work

1. Damage would be dealt to a unit with Shield token(s)
2. Shield token's replacement effect applies
3. Prevent the damage
4. Defeat one Shield token

**Key Points**:
- Only **one** Shield token is defeated per instance of damage
- The **amount** of damage doesn't matter (1 damage or 10 damage = one Shield defeated)
- Multiple Shield tokens protect multiple times (one per instance)

### Multiple Shield Tokens

If a unit has multiple Shield tokens:
- Each instance of damage defeats one Shield token
- Shields are defeated one at a time

**Example**: A unit with 2 Shield tokens is attacked for 3 damage. One Shield prevents the damage and is defeated. Later, it takes 5 damage. The second Shield prevents that damage and is defeated. The next damage will not be prevented.

### Shield Tokens and Overwhelm

If combat damage is prevented by a Shield token:
- The damage is prevented (not dealt)
- Overwhelm does NOT apply (no damage was dealt to calculate excess)

**Example**: A 5-power unit with Overwhelm attacks a 2 HP unit with a Shield token. Shield prevents the damage. No Overwhelm damage is dealt to the base.

---

## Unpreventable Damage

### Definition
Some damage is **unpreventable**, meaning it cannot be prevented by any effect, including Shield tokens.

**Example**: "Deal 3 unpreventable damage to a unit."

### How Unpreventable Damage Works
- Damage prevention effects do not apply
- Shield tokens do not prevent it
- Damage reduction effects still apply (reducing is not preventing)

**Special Rule**: Unpreventable damage overrides "can't be damaged" effects. Even if a unit "can't be damaged," unpreventable damage is still dealt.

---

## Healing

### Definition
Healing removes damage from a unit or base, increasing its remaining HP.

### Healing Abilities
- **Restore X**: "Action: Heal X damage from a base"
- Direct healing: "Heal 2 damage from a unit"

### How Healing Works

1. **Choose target**: Select a unit or base with damage on it
2. **Determine amount**: How much to heal
3. **Remove damage**: Remove that many damage counters
4. **Maximum HP limit**: Cannot heal beyond printed HP

### Healing Limits
- A card cannot be healed beyond its **printed HP**
- Excess healing is ignored

**Example**: A 5 HP base with 2 damage (3 remaining HP) is healed for 4. Only 2 damage is removed (healed to 5 HP). The excess 2 healing is ignored.

### Healing Cards at Maximum HP
If a card is at maximum HP (no damage), healing effects targeting it:
- Can be used (the ability still resolves)
- Do nothing (no damage to remove)

---

## Defeat

### Definition
A card is **defeated** when it is removed from play due to damage or an ability.

### When Units Are Defeated

A unit is defeated when:
1. **Its remaining HP reaches 0** (damage equals or exceeds HP), OR
2. **An ability defeats it directly** (e.g., "Defeat a unit")

### When Bases Are Defeated

A base is defeated when:
- Its remaining HP reaches 0 (damage equals or exceeds HP)

**Important**: When a base is defeated, its owner **immediately loses the game**. No further actions or abilities can be resolved by that player.

---

## Defeat Resolution

### Non-Leader Units

When a non-leader unit is defeated:

1. **Move to discard pile**: The unit is placed in its owner's discard pile
2. **Trigger "When Defeated" abilities**: Any "When Defeated" abilities on the unit trigger
3. **Defeat attached upgrades**: All upgrades attached to it are defeated
4. **Remove from game state**: The unit is no longer in play

**Key Point**: "When Defeated" abilities trigger and resolve even though the card is in the discard pile.

### Leader Units

When a Leader Unit is defeated:

1. **Flip to Leader side**: Turn the card to its Leader side
2. **Move to base zone, exhausted**: Place it in owner's base zone, exhausted
3. **Trigger "When Defeated" abilities**: Any "When Defeated" abilities trigger
4. **Mark Epic Action**: If the Epic Action was used to deploy, place an Epic Action counter on it
5. **Sides swap simultaneously**: Leader Unit side leaves play and Leader side enters play at the same time

See `swu-card-types.md` for complete Leader Unit rules.

### Upgrades

When an upgrade is defeated:

1. **Move to discard pile**: Placed in owner's discard pile
2. **Detach from unit**: Unit loses modifiers and abilities from the upgrade
3. **No "When Defeated" trigger**: Upgrades do not have "When Defeated" abilities

### Token Upgrades

When a token upgrade is defeated:
- **Set aside** (not placed in discard pile)
- Otherwise same as regular upgrades

---

## Responsibility for Defeat

Some abilities care about which player was responsible for defeating a unit. Determine responsibility in this order (stop at the first that applies):

### Order of Responsibility

1. **Direct defeat instruction**: If an ability says "defeat a unit," that ability's controller is responsible
2. **Uniqueness rule**: If defeated due to uniqueness, the controller of the duplicate is responsible
3. **Damage from a controlled unit**: If defeated by damage from a unit a player controls, that player is responsible
4. **Controlled ability**: If defeated by an ability a player controls, that player is responsible
5. **HP modifier removal**: If defeated by having 0 remaining HP due to an HP modifier expiring or being removed, the player whose effect most recently changed its HP is responsible
6. **Regroup phase or effect expiration**: If defeated during Regroup phase or when an effect expires with no clear responsible player, **no player** is responsible
7. **Active player**: If none of the above apply, the **active player** is responsible

### "No Player Responsible"
In some cases, no player is responsible for a defeat:
- During Regroup phase HP checks (unless an ability caused it)
- When an effect expires naturally

This matters for abilities like Bounty that care about who defeated the unit.

---

## "When Defeated" Abilities

### Triggering
When a unit with a "When Defeated" ability is defeated:
1. The unit moves to discard pile (or base zone for Leader Units)
2. The "When Defeated" ability triggers
3. It enters the ability queue
4. It resolves like any other triggered ability

### Resolution from Discard Pile
"When Defeated" abilities resolve from the discard pile (or base zone):
- The card is no longer in play
- The ability still resolves
- The controller of the card (before it was defeated) resolves the ability

**Example**: "When Defeated: Draw a card." The unit is defeated and placed in discard pile. The owner draws a card.

---

## Damage and Defeat Edge Cases

### Simultaneous Defeat
If multiple units are defeated simultaneously:
- All "When Defeated" abilities trigger
- Resolve them according to priority rules (see `swu-timing-and-priority.md`)

### Defeat During Attack
If an attacking unit is defeated during the attack (before combat damage):
- The attack ends immediately
- No combat damage is dealt

If an attacking unit is defeated by combat damage:
- Combat damage is dealt simultaneously (both units deal damage)
- "On Attack" abilities still resolve after combat damage

### Overkill
If damage dealt exceeds a unit's remaining HP:
- The unit is still defeated (same result)
- Excess damage is not carried over (except Overwhelm)

**Example**: A 2 HP unit with 1 remaining HP takes 5 damage. It is defeated. The excess 4 damage is not carried over to anything else.

### Damage on Cards Leaving Play
When a card leaves play:
- All damage on it is removed
- If it re-enters play, it has no damage

**Example**: A unit with 3 damage is returned to hand. When played again, it enters play with no damage.

---

## Common Damage and Defeat Mistakes

### Mistake 1: Damage Reducing Printed HP
**Incorrect**: A 5 HP unit with 2 damage has 3 HP
**Correct**: A 5 HP unit with 2 damage has 5 HP (printed) and 3 remaining HP

### Mistake 2: Shield Tokens Absorbing Amount
**Incorrect**: A Shield token absorbs damage equal to some amount (e.g., 3 damage)
**Correct**: A Shield token prevents one instance of damage (regardless of amount)

### Mistake 3: Multiple Shields Defeated by One Attack
**Incorrect**: One instance of 5 damage defeats all Shield tokens
**Correct**: One instance of damage defeats one Shield token

### Mistake 4: Overwhelm with Prevented Damage
**Incorrect**: Overwhelm triggers even if damage is prevented
**Correct**: Overwhelm only applies if damage is actually dealt (not prevented)

### Mistake 5: Healing Above Maximum
**Incorrect**: A 5 HP unit healed for 10 has 10 HP
**Correct**: A 5 HP unit cannot be healed above 5 HP

### Mistake 6: "When Defeated" Not Triggering
**Incorrect**: "When Defeated" abilities don't trigger if the card is in discard pile
**Correct**: "When Defeated" abilities trigger and resolve from discard pile

### Mistake 7: Damage Persisting When Returned to Hand
**Incorrect**: A unit with damage returned to hand keeps the damage when played again
**Correct**: When a card leaves play, all damage is removed

---

## Special Damage Scenarios

### Damage to Exhausted Units
Exhausted units take damage normally. Being exhausted does not affect how damage is taken.

### Damage to Ready Units
Ready units take damage normally. Being ready does not affect how damage is taken.

### Damage Through Abilities During Combat
Some units have abilities that deal damage during combat (before or during combat damage):
- This damage is dealt first (before combat damage)
- May defeat the defender before combat damage
- If defender is defeated before combat damage, no combat damage is dealt

**Example**: "When this unit attacks: Deal 2 damage to the defender." If this defeats the defender, combat damage is not dealt.

---

## Cross-References

- **Combat**: See `swu-combat-system.md` for combat damage rules
- **Abilities**: See `swu-abilities-system.md` for "When Defeated" triggered abilities
- **Keywords**: See `swu-keywords-complete.md` for Overwhelm, Shielded, Bounty
- **Effects**: See `swu-effects-and-modifiers.md` for damage modification effects
- **Card Types**: See `swu-card-types.md` for base and unit HP rules
- **Timing**: See `swu-timing-and-priority.md` for defeat trigger resolution
