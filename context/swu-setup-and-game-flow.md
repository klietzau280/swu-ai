# Star Wars Unlimited - Setup and Game Flow

## Overview
This document covers initial game setup, the structure of rounds and phases, turn order, and all ways the game can end.

---

## Game Setup

### Prerequisites
Each player needs:
- 1 deck (50+ cards)
- 1 base
- 1 leader
- Token cards set aside (Experience, Shield, unit tokens, Force tokens)
- Damage counters or dice
- Initiative counter

### Setup Steps

Execute these steps in order:

#### 1. Choose Sides
- Each player reveals their base and leader
- Players randomly determine who chooses to go first or second
- The player who goes first receives the initiative counter, ready side up

#### 2. Set Aside Tokens
- Both players set aside all token cards (Experience, Shield, Battle Droid, Clone Trooper, TIE Fighter, X-Wing, Force)
- These tokens are available to both players throughout the game

#### 3. Place Base and Leader
- Each player places their base in their base zone, faceup
- Each player places their leader in their base zone with the Leader side faceup (the horizontal side)

#### 4. Shuffle Deck
- Each player shuffles their 50-card deck thoroughly
- Place the shuffled deck facedown in the deck zone (to the right of the base)

#### 5. Draw Starting Hands
- Each player draws **6 cards** from their deck to form their starting hand

#### 6. Mulligan (Optional)
Starting with the player going second, then the player going first:
- A player may choose to take a mulligan
- To mulligan: Shuffle your hand back into your deck, then draw 6 new cards
- Each player may mulligan **only once**

#### 7. Place Starting Resources
Starting with the player going second, then the player going first:
- A player may place **up to 3 cards** from their hand facedown as resources
- These resources enter play exhausted
- This is optional - a player may place 0, 1, 2, or 3 resources

#### 8. Begin Round 1
The game begins with the Action phase of the first round.

---

## Round Structure

### Overview
Star Wars Unlimited is played in rounds. Each round consists of two phases:

1. **Action Phase** (main phase with alternating turns)
2. **Regroup Phase** (cleanup and preparation for next round)

There is no maximum number of rounds. The game continues until a player wins.

### Round Flow
```
Round Start
  ↓
Action Phase
  ↓
Regroup Phase
  ↓
Next Round (or game ends)
```

---

## Action Phase

### Overview
The Action phase is where most gameplay occurs. Players alternate taking actions until both pass consecutively.

### Starting the Action Phase
- The player with the initiative counter becomes the active player
- That player takes the first action
- After each action, the other player becomes the active player

### Taking Actions
On your turn as the active player, you must take **exactly one** of these five actions:

1. **Play a Card**
2. **Attack With a Unit**
3. **Use an Action Ability**
4. **Take the Initiative**
5. **Pass**

See `swu-actions-detailed.md` for complete rules on each action type.

### Action Restrictions
- You may only take one action per turn
- You must change the game state with your action (except when passing)
- Some actions have additional requirements (e.g., attacking requires a ready unit)

### Alternating Actions
After the active player completes their action:
- The other player becomes the active player
- That player takes one action
- Players continue alternating until both pass consecutively

### Passing
When you pass:
- You take no other action this turn
- Play proceeds to your opponent
- If both players pass consecutively, the Action phase ends immediately

**Important**: Once you pass, you may become active again if your opponent takes an action instead of passing.

### End of Action Phase
The Action phase ends when:
- Both players pass consecutively, OR
- A player wins the game

---

## Regroup Phase

### Overview
The Regroup phase is the cleanup phase that prepares for the next round.

### Regroup Steps

Execute these steps in order:

#### 1. Defeat Units with Zero HP
- Check all units in play
- Any unit with 0 remaining HP is defeated immediately
- Process all defeated units according to defeat rules

#### 2. Ready All Cards
- Both players simultaneously ready all exhausted cards they control
- This includes: units, leaders, bases, resources
- Upgrades are neither ready nor exhausted and are not affected

#### 3. Resource Step
The player with the initiative counter may place 1 card from their hand facedown as a resource. Then the other player may do the same.
- This is optional
- Resources enter play exhausted
- You may choose not to place a resource

#### 4. Draw Cards
Both players simultaneously draw 2 cards from their deck.

**Important**: If a player cannot draw a card because their deck is empty, they take 1 damage to their base for each card they cannot draw.

#### 5. End of Round
- All "end of round" triggered abilities resolve
- Once all such abilities resolve, the next round begins with the Action phase

### Special Notes
- The Regroup phase has no active player
- Players do not take turns during Regroup
- All steps are resolved simultaneously or in the order listed
- Triggered abilities can occur during Regroup (e.g., "When this unit readies")

---

## Initiative System

### The Initiative Counter
A special counter that tracks who is "first" each round.

### Starting Initiative
- The player going first starts with the initiative counter, ready side up
- The other player does not have the initiative

### Initiative Status
The initiative counter has two sides:
- **Ready** (one side up): Player has not used "Take the Initiative" action yet this round
- **Exhausted** (flipped over): Player has used "Take the Initiative" action this round

### Taking the Initiative
During the Action phase, as an action, a player without the initiative may:
1. Take the initiative counter from their opponent
2. Flip it to its exhausted side
3. Immediately pass (ending their turn)

This action can only be taken if:
- Your opponent has the initiative counter
- The counter is ready (has not been used to take initiative this round)

### Effects of Having Initiative
The player with the initiative:
- Acts first each Action phase
- Places resources first during Regroup phase
- Is considered the "active player" during Regroup phase

### Initiative at End of Round
- At the end of the Regroup phase, if the initiative counter is exhausted, flip it to its ready side
- The same player keeps the initiative for the next round
- Initiative only changes hands when the "Take the Initiative" action is used

---

## Timing and Priority

### Action Phase Timing
```
Active Player's Turn
  ↓
[Play Card / Attack / Use Ability / Take Initiative / Pass]
  ↓
Resolve any triggered abilities
  ↓
Check game state (defeat units with 0 HP, check uniqueness, etc.)
  ↓
Other player becomes active
```

### Triggered Abilities During Actions
When an action triggers one or more abilities:
1. Complete the action fully
2. All triggered abilities go into a queue
3. Resolve the queue (see `swu-timing-and-priority.md` for detailed rules)
4. Check game state maintenance
5. Next player becomes active

### No Responses or Reactions
Star Wars Unlimited does not have instant-speed responses or reactions. Once a player takes an action, that action resolves completely before triggered abilities resolve.

---

## Win Conditions

### Ways to Win

#### 1. Defeat Opponent's Base
- If a base has damage equal to or greater than its HP (0 remaining HP), its owner immediately loses
- The opponent immediately wins
- This is checked constantly as part of game state maintenance

#### 2. Deck Out Victory
- If a player cannot draw cards when required (during Regroup or via abilities), they take 1 damage to their base per card not drawn
- If this damage defeats their base, they lose immediately

#### 3. Concession
- A player may concede at any time
- The other player immediately wins

### No Draws
Star Wars Unlimited has no draw conditions. If both bases would be defeated simultaneously, the active player loses first, and their opponent wins.

---

## Turn Order Summary

### First Round
```
Setup → Player 1 (with initiative) acts → Player 2 acts → Player 1 acts → ...
(continue until both pass consecutively)
→ Regroup Phase
```

### Subsequent Rounds
```
Player with initiative acts → Other player acts → ...
(continue until both pass consecutively)
→ Regroup Phase → Next round
```

### Taking Initiative Mid-Round
```
Player A (has initiative) acts
→ Player B uses "Take the Initiative" action
→ Player B now has initiative (exhausted)
→ Player A acts (B just passed)
→ Play continues...
→ In next round, Player B acts first
```

---

## Special Setup Variants

### Premier Format
- Standard setup as described above

### Twin Suns Format (Multiplayer)
Twin Suns is a 4-player format with modified setup and rules. Consult the Twin Suns rules document for complete details.

---

## First Round Special Rules

### No Resources from Hand Before Setup
During setup, players place up to 3 starting resources. After that, the first opportunity to place resources from hand is during the first Regroup phase.

### First Action
The player with the initiative takes the first action of the game with no restrictions (other than normal action rules).

---

## Common Setup Mistakes

### Mistake 1: Drawing Before Resources
**Incorrect**: Draw 6 cards, then place starting resources
**Correct**: Draw 6 cards, optional mulligan, then place starting resources

### Mistake 2: Ready Starting Resources
**Incorrect**: Starting resources enter play ready
**Correct**: Starting resources enter play exhausted

### Mistake 3: Wrong Player Goes First for Resources
**Incorrect**: Player with initiative places starting resources first
**Correct**: Player WITHOUT initiative places starting resources first (during setup only; during Regroup, player with initiative goes first)

### Mistake 4: Drawing During First Regroup
**Incorrect**: Skip drawing during the first Regroup phase
**Correct**: Both players draw 2 cards during every Regroup phase, including the first one

---

## Cross-References

- **Actions**: See `swu-actions-detailed.md` for complete rules on the five actions
- **Resources**: See `swu-deck-resources-aspects.md` for resource placement rules
- **Abilities**: See `swu-abilities-system.md` for triggered ability resolution
- **Timing**: See `swu-timing-and-priority.md` for complex timing scenarios
- **Damage**: See `swu-damage-and-defeat.md` for base defeat rules
