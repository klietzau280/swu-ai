# Star Wars Unlimited - Actions (Detailed)

## Overview
This document provides complete, step-by-step breakdowns of all five action types available during the Action phase. Every action taken during your turn must be one of these five.

---

## The Five Actions

During the Action phase, on your turn as the active player, you must take exactly one of these actions:

1. **Play a Card**
2. **Attack With a Unit**
3. **Use an Action Ability**
4. **Take the Initiative**
5. **Pass**

---

## Action 1: Play a Card

### When You Can Use This Action
- It's your turn (you're the active player)
- You have a card in hand you want to play
- You can pay its cost and any aspect penalty

### Types of Cards You Can Play
- **Units**: Place in ground or space arena
- **Upgrades**: Attach to a unit in play
- **Events**: Resolve ability, then discard

### Step-by-Step: Playing a Unit or Upgrade

#### Step 1: Announce the Card
- Reveal the card from your hand to your opponent
- Announce you are playing it

#### Step 2: Check Play Restrictions
- Verify the card can legally be played
- For upgrades: Verify there is an eligible unit to attach to
- Check for any "can't play" effects

#### Step 3: Calculate Total Cost
- Start with the card's printed cost
- Add aspect penalty (if any)
- Add any additional costs from abilities in effect

**Aspect Penalty Calculation**:
- Count aspect icons on your base and leader (faceup side only)
- Count aspect icons on the card being played
- For each icon on the card NOT provided by base/leader, add 1 to the cost

**Example**: Card costs 4. You have Aggression + Cunning from base/leader. Card has Aggression + Vigilance. Vigilance is not provided, so aspect penalty is +1. Total cost: 5.

#### Step 4: Pay the Cost
- Exhaust ready resources equal to the total cost
- If you cannot pay the full cost, you cannot play the card

#### Step 5: Put the Card Into Play
**For units**:
- Place the unit in its designated arena (ground or space)
- The unit enters play **exhausted**
- Exception: Leader Units enter play **ready** when deployed

**For upgrades**:
- Choose an eligible unit to attach to
- Tuck the upgrade under the unit
- Apply power/HP modifiers immediately

#### Step 6: Resolve "When Played" Abilities
- If the card has a "When Played" ability, it triggers now
- Queue all triggered abilities (see `swu-timing-and-priority.md`)

#### Step 7: Resolve Triggered Abilities
- Resolve all abilities in the queue
- Additional abilities may trigger during this resolution

#### Step 8: Game State Check
- Defeat any units with 0 HP
- Check uniqueness
- Check unattached upgrades
- Check captured units

Your action is complete. The other player becomes active.

---

### Step-by-Step: Playing an Event

#### Step 1: Announce the Event
- Reveal the event from your hand
- Announce you are playing it

#### Step 2: Check Play Restrictions
- Verify the event can legally be played
- Check for any "can't play" effects

#### Step 3: Calculate Total Cost
- Start with the event's printed cost
- Add aspect penalty (if any)
- Add any additional costs from abilities in effect

#### Step 4: Pay the Cost
- Exhaust ready resources equal to the total cost

#### Step 5: Move Event to Discard
- Place the event **directly into your discard pile**
- Events never enter play
- The event is now in your discard pile for the purposes of abilities

#### Step 6: Resolve the Event's Ability
- Resolve the entire text box of the event
- Resolve as much as possible
- If part of the ability cannot be resolved, ignore that part

#### Step 7: Resolve "When You Play an Event" Triggers
- Any abilities that trigger when you play an event now trigger
- Queue all triggered abilities

#### Step 8: Resolve Triggered Abilities
- Resolve all abilities in the queue

#### Step 9: Game State Check
- Defeat any units with 0 HP
- Check uniqueness
- Check unattached upgrades
- Check captured units

Your action is complete. The other player becomes active.

---

## Action 2: Attack With a Unit

### When You Can Use This Action
- It's your turn (you're the active player)
- You control a **ready** unit
- The unit is not restricted from attacking (no "can't attack" effects)

### Step-by-Step: Attacking

#### Step 1: Declare Attacker
- Choose one of your ready units
- Announce that unit is attacking
- **Exhaust the unit immediately**

Once exhausted, the attack is committed. You cannot cancel or change your decision.

#### Step 2: Declare Target
Choose one legal target:

**Ground units can attack**:
- Enemy ground units
- Enemy base

**Space units can attack**:
- Enemy space units
- Enemy base

**Important**: Units cannot attack targets in the other arena. Ground units cannot attack space units, and vice versa.

#### Step 3: Check for Sentinel
- If you declared an attack against the enemy base
- Check if the enemy controls any units with **Sentinel** in the same arena as your attacker
- If yes, you **must** change your target to one of those Sentinel units instead

**Sentinel Rule**: If an enemy unit with Sentinel is in the same arena, you cannot attack the base or non-Sentinel units until all Sentinel units are defeated.

#### Step 4: Apply "When Attacking" Abilities
- Any abilities that trigger "When [this unit] attacks" trigger now
- Any abilities that trigger "When a unit attacks" trigger now
- Queue all triggered abilities

#### Step 5: Resolve Triggered Abilities
- Resolve all abilities in the queue
- Additional abilities may trigger during resolution

#### Step 6: Defender Declared
The target becomes the "defender" for this attack.

#### Step 7: Apply "When Attacked" Abilities
- Any abilities that trigger "When [this unit] is attacked" trigger now
- Any abilities that trigger "When attacked" trigger now
- Queue all triggered abilities

#### Step 8: Resolve Triggered Abilities
- Resolve all abilities in the queue

#### Step 9: Deal Combat Damage
**If the defender is a unit**:
- The attacker deals damage to the defender equal to the attacker's power
- The defender deals damage to the attacker equal to the defender's power
- This damage is dealt **simultaneously**

**If the defender is a base**:
- The attacker deals damage to the base equal to the attacker's power
- The base does not deal damage back
- The attacking unit remains in its arena (does not move)

#### Step 10: Apply Overwhelm (If Applicable)
If the attacker has the **Overwhelm** keyword and is attacking a unit:
- Check if the attacker's power exceeds the defender's remaining HP
- If yes, deal the excess damage to the enemy base
- See `swu-keywords-complete.md` for complete Overwhelm rules

#### Step 11: Resolve "On Attack" Abilities
- Any abilities that trigger "On Attack" resolve now
- Queue and resolve triggered abilities

#### Step 12: Game State Check
- Defeat any units with 0 HP
- Check if enemy base is defeated (check for win condition)
- Check uniqueness
- Check unattached upgrades

Your action is complete. The other player becomes active.

---

### Special Attack Rules

#### Sentinel Priority
Sentinel units **must** be attacked before the base or non-Sentinel units. If multiple Sentinel units are in the same arena, the attacker may choose which one to attack.

#### Grit
Units with the **Grit** keyword can attack enemy units even while exhausted. However, they still cannot attack bases while exhausted.

#### Attacking the Same Target Multiple Times
You may attack the same unit or base multiple times in a round with different units. There is no limit to how many times a target can be attacked.

#### Units Attacking on the Turn They Enter Play
Non-leader units enter play exhausted and therefore cannot attack on the turn they are played (unless readied by an ability). Leader Units enter play ready when deployed and can attack immediately.

---

## Action 3: Use an Action Ability

### When You Can Use This Action
- It's your turn (you're the active player)
- You control a card with an action ability
- The ability is not restricted (e.g., once per round limit already used)

### Types of Action Abilities

#### Standard Action Abilities
Format: **Action:** [Cost, if any]: [Effect]

**Example**: "Action: Exhaust this unit → Ready another friendly unit."

#### Epic Action Abilities
Format: **Epic Action:** [Effect]

**Example**: "Epic Action: If you control 7 or more resources, deploy this leader."

Epic Actions can only be used **once per game** per instance of the ability.

### Step-by-Step: Using an Action Ability

#### Step 1: Declare the Ability
- Announce which card's action ability you are using
- Indicate which ability if the card has multiple action abilities

#### Step 2: Check Restrictions
- Verify the ability can be used (no "can't use" effects)
- For Epic Actions: Verify it hasn't been used before (check for Epic Action counter)
- For "once per round/phase" abilities: Verify it hasn't been used this round/phase

#### Step 3: Pay Costs
If the ability has a cost (e.g., "Exhaust this unit," "Pay 2 resources"):
- Pay all costs before resolving the effect
- If you cannot pay the full cost, you cannot use the ability

Common costs:
- **Exhaust icon (⏏)**: Exhaust the card
- **Resource cost**: Exhaust resources
- **Discard**: Discard cards from hand
- **Defeat**: Defeat units you control

#### Step 4: Choose Targets and Options
If the ability requires targets or choices:
- Choose all targets now (must be legal targets)
- Make any required choices (e.g., "choose ground or space")

#### Step 5: Resolve the Ability Effect
- Resolve the entire effect as written
- Resolve as much as possible
- Ignore any parts that cannot be resolved

#### Step 6: Mark Epic Action (If Applicable)
If you used an Epic Action ability:
- Place an Epic Action counter on the ability
- That specific instance of the Epic Action cannot be used again this game

#### Step 7: Resolve Triggered Abilities
- Any abilities that triggered during resolution now go into the queue
- Resolve all triggered abilities

#### Step 8: Game State Check
- Defeat any units with 0 HP
- Check uniqueness
- Check unattached upgrades
- Check captured units

Your action is complete. The other player becomes active.

---

### Special Cases for Action Abilities

#### Multiple Action Abilities
If a card has multiple action abilities (e.g., an action and an Epic Action), using one action ability takes your entire action. You cannot use multiple action abilities in a single action.

#### Action Abilities on Upgrades
If you control an upgrade (even one attached to an enemy unit), you can use its action abilities on your turn.

#### Action Abilities on Opponent's Units
You cannot use action abilities on units your opponent controls (unless you take control of that unit via an ability).

---

## Action 4: Take the Initiative

### When You Can Use This Action
- It's your turn (you're the active player)
- Your opponent currently has the initiative counter
- The initiative counter is **ready** (not exhausted)

### Step-by-Step: Taking the Initiative

#### Step 1: Announce Taking Initiative
- Declare you are taking the initiative

#### Step 2: Take the Initiative Counter
- Take the initiative counter from your opponent
- Place it in front of you

#### Step 3: Flip to Exhausted Side
- Flip the initiative counter to its exhausted side
- This indicates it has been used this round

#### Step 4: Immediately Pass
- You must pass after taking the initiative
- No other effects resolve
- Your turn ends immediately

Your action is complete. Your opponent becomes active.

---

### Initiative Timing and Strategy

#### When to Take Initiative
Taking the initiative is strategic:
- You will act first next round
- You deny your opponent the first action next round
- You give up your current action to do so

**Common scenarios**:
- You want to attack first next round
- You want to play a critical card before your opponent acts
- Your opponent has lethal if they act first next round

#### Initiative Does Not Change Immediately
Taking the initiative does not make you the active player immediately. Your opponent becomes active after you pass.

#### Initiative in the Next Round
At the start of the next Action phase, the player with the initiative (you) acts first, regardless of who passed last.

---

## Action 5: Pass

### When You Can Use This Action
- It's your turn (you're the active player)
- Always available (no restrictions)

### Step-by-Step: Passing

#### Step 1: Announce Pass
- Declare "Pass" or indicate you are not taking an action

#### Step 2: Pass is Complete
- No effects occur
- No abilities trigger
- Game state does not change

#### Step 3: Check for Consecutive Passes
- If your opponent also passed on their last turn, the Action phase ends immediately
- Proceed to the Regroup phase

#### Step 4: Opponent Becomes Active
- If your opponent did not pass on their last turn, they become active
- They may take any action (including passing again)

---

### Passing Strategy

#### When to Pass
- You have no beneficial actions available
- You want to see what your opponent does
- You want to move to the Regroup phase to draw cards and ready units

#### Passing Does Not Lock You Out
If you pass and your opponent takes an action, you become active again and may take an action (you are not forced to pass again).

#### Consecutive Passing to End Phase
Both players must pass consecutively to end the Action phase. This means:
- Player A passes
- Player B passes
- Action phase ends

If Player B takes an action instead of passing, Player A becomes active again and may take an action.

---

## Action Timing Summary

### General Action Structure
```
Your Turn as Active Player
  ↓
Choose one of five actions
  ↓
Announce and begin resolving the action
  ↓
[Action-specific steps]
  ↓
Resolve triggered abilities
  ↓
Game state check
  ↓
Other player becomes active
```

### No Take-Backs
Once you begin resolving an action (e.g., exhausting a unit to attack, paying a cost), you cannot reverse that action. Make sure you are certain before committing.

---

## Common Action Mistakes

### Mistake 1: Attacking While Exhausted
**Incorrect**: Attacking with an exhausted unit (unless it has Grit and is attacking a unit)
**Correct**: Only ready units can attack (with Grit exception)

### Mistake 2: Not Paying Aspect Penalty
**Incorrect**: Playing a card without paying for off-aspect icons
**Correct**: Calculate and pay aspect penalty when playing from hand

### Mistake 3: Using Multiple Actions
**Incorrect**: "I'll attack with this unit and then use this action ability."
**Correct**: Choose one action per turn

### Mistake 4: Taking Initiative While Holding It
**Incorrect**: Using "Take the Initiative" action when you already have initiative
**Correct**: You can only take initiative from your opponent

### Mistake 5: Events Entering Play
**Incorrect**: Placing an event card in front of you "in play" while resolving it
**Correct**: Events go directly to discard pile (though you may place them temporarily for reference, they are considered to be in the discard pile)

---

## Cross-References

- **Setup and Flow**: See `swu-setup-and-game-flow.md` for Action phase structure
- **Combat**: See `swu-combat-system.md` for detailed attack resolution
- **Abilities**: See `swu-abilities-system.md` for action ability rules
- **Keywords**: See `swu-keywords-complete.md` for Sentinel, Grit, Overwhelm rules
- **Timing**: See `swu-timing-and-priority.md` for triggered ability resolution
- **Resources**: See `swu-deck-resources-aspects.md` for aspect penalty rules
