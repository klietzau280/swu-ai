# Star Wars Unlimited - Timing and Priority

## Overview
This document covers the ability queue system, priority rules for resolving multiple triggered abilities, nested triggers, and all timing-related edge cases.

---

## The Ability Queue

### What is the Ability Queue?
The ability queue is a conceptual "stack" where triggered abilities wait to be resolved. When multiple abilities trigger, they enter the queue and resolve one at a time according to priority rules.

### How the Queue Works

1. **Action or effect resolves completely**
2. **All triggered abilities from that action/effect enter the queue**
3. **Resolve the queue according to priority rules** (see below)
4. **If new abilities trigger during resolution, add them to the queue**
5. **Continue until the queue is empty**

---

## When Abilities Trigger

### Triggering Windows
Triggered abilities trigger when their condition is met:
- "When Played" → When a card is played and enters play
- "When Defeated" → When a unit is defeated
- "When this unit attacks" → When the unit attacks
- "When a unit is dealt damage" → When any unit takes damage

### Triggering vs Resolving
**Important distinction**:
- **Triggering**: The ability goes into the queue (happens immediately when condition is met)
- **Resolving**: The ability's effect actually happens (happens later, when it's the ability's turn in the queue)

---

## Priority Rules

When multiple abilities are in the queue, resolve them in this order:

### Priority Order

1. **Active player's abilities first**
2. **Among active player's abilities: Choose order**
3. **Then non-active player's abilities**
4. **Among non-active player's abilities: Choose order**

### Step-by-Step Priority Resolution

1. Check the queue: Are there triggered abilities waiting?
2. Identify active player's abilities in the queue
3. Active player chooses one of their abilities and resolves it
4. If new abilities trigger, add them to the queue
5. Repeat steps 2-4 until active player has no abilities in the queue
6. Identify non-active player's abilities in the queue
7. Non-active player chooses one of their abilities and resolves it
8. If new abilities trigger, add them to the queue
9. Repeat steps 6-8 until non-active player has no abilities in the queue
10. Queue is empty; return to action phase

### Who is the Active Player?
- During an action: The player currently taking the action
- During Regroup phase: The player with the initiative counter
- Outside of actions: The player with the initiative counter

---

## Examples of Priority Resolution

### Example 1: Simple Queue

**Scenario**: Player A (active) plays a unit with "When Played: Draw a card." Player B controls a unit with "When a unit is played: Deal 1 damage to it."

**Resolution**:
1. Player A's unit enters play
2. Both abilities trigger and enter the queue:
   - Player A: "When Played: Draw a card"
   - Player B: "When a unit is played: Deal 1 damage"
3. Active player (A) resolves their ability first: Draw a card
4. Then non-active player (B) resolves their ability: Deal 1 damage to the unit

---

### Example 2: Multiple Abilities, Same Player

**Scenario**: Player A (active) plays a unit. Player A controls two other units, each with "When a unit is played: Draw a card."

**Resolution**:
1. Player A's unit enters play
2. Three abilities trigger (the played unit's "When Played" + two other units' abilities)
3. Active player (A) has all three abilities
4. Player A chooses the order to resolve them
5. Player A resolves each ability one at a time in chosen order

---

### Example 3: Nested Triggers

**Scenario**: Player A (active) plays a unit with "When Played: Draw a card." The card they draw has "When you draw this: Deal 2 damage to a unit."

**Resolution**:
1. Player A plays the unit
2. "When Played: Draw a card" triggers and enters the queue
3. Player A resolves "When Played": Draw a card
4. As they draw, "When you draw this" triggers and enters the queue
5. Player A resolves "When you draw this": Deal 2 damage to a unit
6. Queue is now empty

---

## Nested Triggers

### Definition
Nested triggers occur when resolving one ability causes another ability to trigger.

### How Nested Triggers Work

1. **Resolve current ability**
2. **If it causes another ability to trigger, add that ability to the queue**
3. **Finish resolving the current ability**
4. **The new ability waits in the queue**
5. **Continue with priority resolution**

### Deep Nesting
Nested triggers can go multiple levels deep:
- Ability A triggers B
- B triggers C
- C triggers D
- And so on...

Each triggered ability joins the queue and is resolved according to priority rules.

---

## Simultaneous Triggers

### Definition
Simultaneous triggers occur when multiple abilities trigger from the same event at the same time.

### How to Handle Simultaneous Triggers

**All triggered abilities from the same event enter the queue at the same time**, then are resolved according to priority rules.

**Example**: You play a unit. Three abilities trigger "When a unit is played." All three enter the queue simultaneously, then resolve according to priority.

---

## Continuous Effects and the Queue

### Continuous Effects Don't Use the Queue
Constant abilities create continuous effects that do **not** use the ability queue:
- They apply immediately
- They don't trigger or resolve
- They simply exist as facts about the game state

**Example**: "Units you control get +1/+1" is a continuous effect. It doesn't trigger or use the queue; it's always active.

---

## Game State Checks

### When Game State is Checked
After each action and after resolving the ability queue, perform game state maintenance:

1. **Base defeat check**: If a base has 0 remaining HP, its owner loses
2. **Uniqueness check**: Defeat duplicate unique cards
3. **Unattached upgrade check**: Defeat unattached upgrades
4. **Captured unit check**: Free captured units if captor is gone
5. **Zero HP check**: Defeat units with 0 remaining HP

**Important**: Game state checks happen **after the queue is empty**, not during resolution.

---

## Timing of Specific Abilities

### "When Played" Abilities
**Trigger**: When the card is played and enters play (after paying cost)

**Timing**:
1. Pay cost
2. Card enters play
3. "When Played" triggers and enters the queue
4. Resolve the queue

### "When Defeated" Abilities
**Trigger**: When the card is defeated (moves to discard or base zone)

**Timing**:
1. Card is defeated
2. Card moves to discard pile (or base zone for Leader Units)
3. "When Defeated" triggers and enters the queue (even though card is no longer in play)
4. Resolve the queue

### "When Attacking" Abilities
**Trigger**: After attacker is declared and exhausted, before defender is declared

**Timing**: See `swu-combat-system.md` for complete attack sequence timing.

### "When Attacked" Abilities
**Trigger**: After defender is declared

**Timing**: See `swu-combat-system.md` for complete attack sequence timing.

### "On Attack" Abilities
**Trigger**: After combat damage is dealt

**Timing**: See `swu-combat-system.md` for complete attack sequence timing.

---

## Event Resolution Timing

### Events and Triggered Abilities
When you play an event:

1. **Pay cost** (including aspect penalty)
2. **Event moves to discard pile**
3. **Event's ability resolves completely**
4. **Then "When you play an event" abilities trigger and enter the queue**
5. **Resolve the queue**

**Key Point**: The event's ability must resolve fully before "When you play an event" abilities trigger.

---

## Action Ability Timing

### Using an Action Ability
When you use an action ability:

1. **Announce the ability**
2. **Pay costs**
3. **Choose targets**
4. **Resolve the ability's effect**
5. **Triggered abilities from the effect enter the queue**
6. **Resolve the queue**

---

## Replacement Effects and Timing

### Replacement Effects Don't Use the Queue
Replacement effects modify events as they happen:
- They don't trigger or enter the queue
- They simply replace the event
- The replaced event is what actually happens

**Example**: Shield token prevents damage. When damage would be dealt, the Shield token's replacement effect applies immediately (preventing the damage and defeating the Shield). This doesn't use the queue.

---

## Complex Timing Scenarios

### Scenario: Ability Triggers During Its Own Resolution

**Setup**: An ability that draws cards, and the drawn card triggers "When you draw this."

**Resolution**:
1. Start resolving "Draw 2 cards" ability
2. Draw first card
3. If it has "When you draw this," that ability triggers and enters the queue (but doesn't resolve yet)
4. Draw second card
5. If it has "When you draw this," that ability triggers and enters the queue
6. Finish resolving "Draw 2 cards" (both cards are now drawn)
7. Now resolve the queue: First "When you draw this," then second "When you draw this"

---

### Scenario: Multiple "When Defeated" Triggers

**Setup**: Three units are defeated simultaneously (e.g., by an ability that says "Defeat all units").

**Resolution**:
1. All three units move to discard pile simultaneously
2. All three "When Defeated" abilities trigger and enter the queue simultaneously
3. Resolve according to priority rules (active player's abilities first, in chosen order; then non-active player's abilities in chosen order)

---

### Scenario: Ability Removes Itself

**Setup**: A unit has "When this unit attacks: Defeat this unit."

**Resolution**:
1. Unit attacks (exhausted, target declared)
2. "When this unit attacks" triggers and enters the queue
3. Resolve all "When Attacking" abilities
4. Resolve "Defeat this unit": Unit is defeated and moves to discard pile
5. "When Defeated" ability (if any) triggers and enters the queue
6. Resolve the queue
7. Continue with the attack (but the attacker is no longer in play, so no combat damage)

---

## Optional Abilities and Timing

### "You May" Abilities
When an optional ability triggers:
1. It enters the queue
2. When it's time to resolve, the controller chooses whether to resolve it
3. If they choose not to, the ability does nothing and is removed from the queue

### "If You Do" Conditionals
Some abilities have conditional effects:

**Format**: "Do X. If you do, Y."

**Resolution**:
1. Attempt to do X
2. Check: Was X successfully done?
3. If yes: Do Y
4. If no: Y does not happen

---

## Common Timing Mistakes

### Mistake 1: Resolving Non-Active Player's Abilities First
**Incorrect**: Non-active player resolves their abilities before active player
**Correct**: Active player resolves all their abilities first, then non-active player

### Mistake 2: Interrupting Current Ability
**Incorrect**: When an ability triggers during another ability's resolution, resolve it immediately
**Correct**: Let the current ability finish resolving, then resolve the triggered ability

### Mistake 3: Game State Checks During Queue
**Incorrect**: Check for 0 HP units after each ability in the queue resolves
**Correct**: Check for 0 HP units after the entire queue is empty

### Mistake 4: Continuous Effects Using the Queue
**Incorrect**: Constant abilities trigger and enter the queue
**Correct**: Constant abilities never trigger; they're always active

### Mistake 5: Replacement Effects Using the Queue
**Incorrect**: Shield token ability triggers and enters the queue when damage is dealt
**Correct**: Shield token is a replacement effect; it applies immediately without using the queue

---

## Timing Diagram

### Complete Action Timing

```
Player Takes Action
  ↓
Action Resolves Completely
  ↓
Triggered Abilities Enter Queue
  ↓
[Queue Resolution Phase]
  ↓
Active Player Chooses One Ability (if any)
  ↓
Resolve That Ability
  ↓
(If new abilities trigger, add to queue)
  ↓
Repeat Until Active Player Has No Abilities in Queue
  ↓
Non-Active Player Chooses One Ability (if any)
  ↓
Resolve That Ability
  ↓
(If new abilities trigger, add to queue)
  ↓
Repeat Until Non-Active Player Has No Abilities in Queue
  ↓
[Queue is Empty]
  ↓
Game State Maintenance
  ↓
Action Complete
  ↓
Other Player Becomes Active
```

---

## Priority Tips for Players

### Tip 1: Active Player Has Control
The active player resolves all their abilities first, giving them significant control over the order of effects.

### Tip 2: Trigger Order Matters
Within your own abilities, you choose the order. This can be strategically important.

**Example**: You have two abilities:
- "Draw a card"
- "Discard a card"

If you resolve "Draw a card" first, you draw before discarding (giving you more options for what to discard).

### Tip 3: Opponent's Abilities Resolve Last
Your opponent's triggered abilities always resolve after yours (if you're the active player). Plan accordingly.

---

## Cross-References

- **Abilities**: See `swu-abilities-system.md` for ability types and triggering conditions
- **Combat**: See `swu-combat-system.md` for attack sequence timing
- **Actions**: See `swu-actions-detailed.md` for action resolution timing
- **Effects**: See `swu-effects-and-modifiers.md` for continuous and replacement effects
- **Fundamentals**: See `swu-fundamentals.md` for active player rules
