# Star Wars Unlimited - Effects and Modifiers

## Overview
This document covers how effects modify the game state, including lasting effects, delayed effects, replacement effects, and continuous modifiers.

---

## Types of Effects

Star Wars Unlimited has three main types of effects:

1. **Instant Effects** - Resolve immediately and are done
2. **Lasting Effects** - Create ongoing modifications for a specified duration
3. **Delayed Effects** - Set up future effects that trigger later

---

## Instant Effects

### Definition
Instant effects resolve once and are complete. They change the game state immediately and do not create ongoing effects.

### Examples
- "Deal 3 damage to a unit"
- "Draw 2 cards"
- "Defeat a unit"
- "Ready a unit"
- "Take control of a unit"

### Resolution
1. The ability resolves
2. The effect happens immediately
3. The effect is complete (no ongoing tracking needed)

---

## Lasting Effects

### Definition
Lasting effects create ongoing modifications to the game state that persist for a specified duration.

### Duration Types

#### "For This Phase"
The effect lasts until the end of the current phase (Action phase or Regroup phase).

**Example**: "This unit gets +2/+2 for this phase."
- Applied immediately
- Lasts until the current phase ends
- Removed at phase end

#### "For This Round"
The effect lasts until the end of the current round (through both Action and Regroup phases).

**Example**: "Units you control get +1/+0 for this round."
- Applied immediately
- Lasts through Action phase and Regroup phase
- Removed at the end of Regroup phase

#### "Until End of Phase"
Same as "for this phase."

#### "Until End of Round"
Same as "for this round."

#### "While [Condition]"
The effect lasts as long as the specified condition is true.

**Example**: "This unit gets +2/+2 while attacking."
- Applied when the condition becomes true
- Removed when the condition becomes false
- Can apply and unapply multiple times

#### "For the Rest of the Game"
The effect is permanent and lasts until the game ends or the affected card leaves play.

**Example**: "This unit gains Ambush for the rest of the game."
- Applied immediately
- Never expires (unless the unit leaves play)

### Lasting Effect Tracking

#### Modifiers Stack
Multiple lasting effects that modify the same characteristic stack cumulatively.

**Example**: A unit gets +1/+1 for this phase, then gets +2/+0 for this phase. It now has +3/+1 total for this phase.

#### Expiration
When a lasting effect expires:
- Remove the modification
- Recalculate the affected values
- Check game state (e.g., units may now have 0 HP)

**Example**: A unit with 2/2 gets +0/+3 for this phase. It has 2/5. At end of phase, the effect expires. It returns to 2/2.

---

## Power and HP Modifiers

### How Modifiers Work

Power and HP can be modified by:
- Upgrades (printed modifiers)
- Lasting effects from abilities
- Constant abilities

### Calculating Modified Power/HP

**Layer System**:
1. Start with base printed value
2. Apply upgrades (cumulative)
3. Apply constant ability modifiers
4. Apply lasting effect modifiers

**Example**: A unit with printed 3/4 has:
- Experience token (+1/+1 from upgrade)
- Constant ability giving +1/+0
- Lasting effect giving +2/+2 for this phase

Calculation:
- Base: 3/4
- After upgrade: 4/5
- After constant: 5/5
- After lasting effect: 7/7

### Minimum Values
- Power can be 0 or negative (deals no damage)
- HP can be 0 or negative (unit is defeated)
- Cost can be reduced to 0 (minimum)

### Temporary vs Permanent Modifiers

#### Temporary Modifiers
Modifiers that expire or are conditional:
- "This unit gets +2/+2 for this phase"
- "This unit gets +1/+1 while attacking"

#### Permanent Modifiers (While in Play)
Modifiers that last as long as the source is in play:
- Upgrades (give permanent modifiers while attached)
- "This unit gets +1/+1 for the rest of the game"

### Losing Modifiers

A card loses modifiers when:
- It leaves play
- The source of the modifier is removed (upgrade defeated, effect expires)
- An ability explicitly removes the modifier

**Example**: A unit with +2/+2 from an upgrade has that modifier removed when the upgrade is defeated.

---

## Delayed Effects

### Definition
Delayed effects are effects that are set up now but trigger or resolve at a future time.

### Creating Delayed Effects
Some abilities create delayed effects with phrases like:
- "At the end of this phase, [effect]"
- "At the start of the next round, [effect]"
- "When this unit is defeated this phase, [effect]"

### Delayed Effect Resolution

When the specified time or condition occurs:
1. The delayed effect triggers
2. It resolves like a triggered ability
3. The delayed effect is removed (one-time use)

### Examples

#### "At the End of This Phase"
**Card Text**: "Ready a unit. At the end of this phase, exhaust that unit."

**Resolution**:
1. Immediate effect: Ready a unit
2. Delayed effect created: "At end of phase, exhaust that unit"
3. At end of Action phase: Delayed effect triggers, exhaust the unit

#### "When [Condition] This Phase"
**Card Text**: "Choose a unit. When that unit attacks this phase, it gets +3/+0."

**Resolution**:
1. Immediate: Choose a unit
2. Delayed effect created: "When that unit attacks this phase, it gets +3/+0"
3. When/if the unit attacks: Delayed effect triggers, apply +3/+0

### Tracking Delayed Effects
Delayed effects persist even if:
- The source card leaves play
- The controller changes
- Other game state changes occur

The delayed effect will still trigger at the specified time.

---

## Replacement Effects

### Definition
Replacement effects modify how events occur instead of creating separate effects afterward.

### Common Replacement Effect Phrases
- "Instead of [X], [Y]"
- "If [X] would happen, [Y] instead"
- "Damage dealt to [target] is reduced by [amount]"

### How Replacement Effects Work

When an event would occur:
1. Check for replacement effects that apply
2. Apply the replacement (modify the event)
3. The modified event occurs
4. No additional triggers for the original event (it was replaced)

### Examples

#### Damage Reduction
**Card Text**: "Damage dealt to this unit is reduced by 1."

**Resolution**:
- An ability would deal 3 damage to this unit
- Replacement effect applies: Reduce by 1
- The unit takes 2 damage instead of 3

#### Damage Prevention
**Card Text**: "If damage would be dealt to attached unit, prevent that damage. If you do, defeat a Shield token on it."

**Resolution**:
- Damage would be dealt to the attached unit
- Replacement effect applies: Prevent that damage
- Instead, defeat a Shield token
- The unit takes no damage

#### Modified Entry
**Card Text**: "Units you play enter play ready instead of exhausted."

**Resolution**:
- You play a unit (normally enters exhausted)
- Replacement effect applies: Enter ready instead
- The unit enters play ready

### Multiple Replacement Effects

If multiple replacement effects apply to the same event:
1. The controller of the affected object chooses the order
2. Apply replacement effects one at a time
3. Each replacement effect may change how subsequent replacements apply

---

## Continuous Effects

### Definition
Continuous effects are effects that are always "on" as long as their source is in play. These are typically from constant abilities.

### Examples
- "Units you control have Sentinel"
- "Your opponent's units cost 1 more to play"
- "This unit gets +1/+1 for each resource you control"

### How Continuous Effects Work

Continuous effects:
- Do not use the stack or queue
- Apply immediately when the source enters play
- Are constantly checked and updated
- Are removed when the source leaves play

### Dynamic Continuous Effects

Some continuous effects change as the game state changes:

**Example**: "This unit gets +1/+1 for each resource you control."
- If you control 3 resources: +3/+3
- If you place another resource: +4/+4 (automatically updates)
- If a resource is defeated: +3/+3 again

### Layer System for Continuous Effects

When multiple continuous effects modify the same characteristic:

**Priority Order**:
1. Base printed value
2. Upgrade modifiers
3. Continuous effects from abilities
4. Lasting effects from temporary abilities

Within the same layer, effects are applied in timestamp order (oldest first).

---

## Gaining and Losing Abilities

### Gaining Abilities

Some effects grant abilities to cards:

**Phrasing**:
- "This unit gains [ability]"
- "Attached unit gains [ability]"
- "Units you control have [ability]"

**Rules**:
- The card is considered to have that ability
- The ability functions as if printed on the card
- The ability can be used/applied normally

**Example**: "Attached unit gains Sentinel."
- The attached unit has Sentinel
- It functions exactly like a printed Sentinel

### Losing Abilities

Some effects remove abilities from cards:

**Phrasing**:
- "This unit loses all abilities"
- "That unit loses [specific ability]"

**Rules**:
- The card no longer has the specified abilities
- Action abilities cannot be used
- Constant abilities stop applying
- Triggered abilities do not trigger

**Example**: "Target unit loses all abilities until end of phase."
- The unit has no abilities for the rest of the phase
- Constant abilities from it no longer apply
- It cannot use action abilities

### Gaining Multiple Copies of the Same Ability

If a card gains the same ability multiple times:

**Non-Numbered Keywords** (e.g., Sentinel, Ambush):
- Do not stack
- Having Sentinel twice = having Sentinel once

**Numbered Keywords** (e.g., Raid 1, Bounty 2):
- Stack additively
- Raid 1 + Raid 1 = Raid 2

**Non-Keyword Abilities**:
- Each instance applies separately
- May trigger or apply multiple times

---

## Cost Modification

### Increasing Costs
Some abilities increase the cost to play cards:

**Example**: "Your opponent's units cost 1 more to play."

**Rules**:
- Add the cost increase when calculating total cost
- Affects the resource cost only (not aspect penalty)
- Multiple cost increases stack

### Reducing Costs
Some abilities reduce the cost to play cards:

**Example**: "Units you play cost 1 less to play."

**Rules**:
- Subtract the cost reduction when calculating total cost
- Cost cannot be reduced below 0
- Multiple cost reductions stack
- Aspect penalty is calculated on the **original printed cost**, not the reduced cost

### Cost Calculation Order

When playing a card:
1. Start with printed cost
2. Apply cost increases
3. Apply cost reductions
4. Minimum cost is 0
5. Calculate aspect penalty based on **original printed cost**
6. Pay total cost (modified cost + aspect penalty)

**Example**: A 5-cost unit with Vigilance aspect. You have Vigilance (no aspect penalty). An ability gives "Units cost 1 less." Another ability gives "Units cost 2 less."
- Printed cost: 5
- Cost reductions: -1 and -2 = -3 total
- Final cost: 5 - 3 = 2
- Aspect penalty: 0 (Vigilance matches)
- Total to pay: 2

---

## "For Each" Effects

### Definition
"For each" effects scale based on a quantity that is counted when the ability resolves.

### Examples
- "Deal 1 damage for each resource you control"
- "Draw a card for each unit in the space arena"
- "This unit gets +1/+0 for each upgrade on it"

### Resolution

When a "for each" ability resolves:
1. Count the specified quantity
2. Multiply the effect by that count
3. Apply the result

**Example**: "Deal 1 damage to a unit for each resource you control."
- You control 6 resources
- Deal 1 × 6 = 6 damage

### Dynamic "For Each" (Continuous)

Some "for each" effects are continuous and update dynamically:

**Example**: "This unit gets +1/+1 for each resource you control."
- You control 3 resources: Unit has +3/+3
- You place another resource: Unit now has +4/+4
- Resource defeated: Unit now has +3/+3 again

---

## Duration Edge Cases

### Effects That Last "Until" a Condition

**Example**: "This unit gets +2/+2 until it attacks."

**Rules**:
- The effect applies immediately
- The effect persists until the condition occurs
- Once the condition occurs, the effect expires
- If the condition never occurs, the effect persists indefinitely (or until the card leaves play)

### Effects on Cards That Leave Play

When a card with a lasting effect leaves play:
- Effects it granted to other cards expire
- Effects it had on itself are irrelevant (it's no longer in play)

**Example**: A unit with "Units you control get +1/+1" is defeated. All friendly units immediately lose the +1/+1.

### Effects on Cards That Re-Enter Play

When a card leaves play and re-enters play:
- All previous effects on it are removed
- It is considered a new instance of that card
- Effects are not carried over

**Example**: A unit with +3/+3 from lasting effects is returned to hand, then played again. It enters as its base stats (no +3/+3).

---

## Common Effect Mistakes

### Mistake 1: Aspect Penalty on Reduced Cost
**Incorrect**: Calculate aspect penalty on the reduced cost
**Correct**: Calculate aspect penalty on the original printed cost

### Mistake 2: Lasting Effects Persisting After Source Leaves
**Incorrect**: Effects from a card persist after it leaves play
**Correct**: When the source leaves play, its lasting effects expire immediately

### Mistake 3: Replacement Effects Triggering Original Event
**Incorrect**: A replacement effect modifies the event, then the original event also happens
**Correct**: The replacement effect replaces the original event; only the replacement happens

### Mistake 4: Continuous Effects "Stacking" Incorrectly
**Incorrect**: Gaining Sentinel twice makes it "double Sentinel"
**Correct**: Non-numbered keywords do not stack; Sentinel twice = Sentinel once

### Mistake 5: Dynamic "For Each" Not Updating
**Incorrect**: "This unit gets +1/+1 for each resource you control" counts resources once when applied
**Correct**: It updates continuously as the number of resources changes

---

## Cross-References

- **Abilities**: See `swu-abilities-system.md` for how effects are created by abilities
- **Combat**: See `swu-combat-system.md` for how modifiers affect combat damage
- **Timing**: See `swu-timing-and-priority.md` for when effects are applied
- **Damage**: See `swu-damage-and-defeat.md` for damage modification and prevention
- **Upgrades**: See `swu-upgrades-attachments.md` for upgrade modifiers
