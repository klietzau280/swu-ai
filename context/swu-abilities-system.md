# Star Wars Unlimited - Abilities System

## Overview
This document covers all four types of abilities in Star Wars Unlimited: Action abilities, Constant abilities, Event abilities, and Triggered abilities. Understanding how abilities work is crucial to mastering the game.

---

## The Four Ability Types

Every ability in Star Wars Unlimited falls into one of four categories:

1. **Action Abilities** - Activated during your turn as an action
2. **Constant Abilities** - Always active while the card is in play
3. **Event Abilities** - Resolve when events are played
4. **Triggered Abilities** - Trigger automatically when conditions are met

---

## Action Abilities

### Definition
Action abilities are abilities that a player can choose to use on their turn by taking the "Use an Action Ability" action.

### Format

#### Standard Action
**Action:** [Cost, if any]: [Effect]

**Examples**:
- "Action: Exhaust this unit → Deal 1 damage to a unit."
- "Action: Draw a card."

#### Epic Action
**Epic Action:** [Effect]

**Examples**:
- "Epic Action: If you control 7 or more resources, deploy this leader."
- "Epic Action: Defeat this unit. If you do, your opponent discards their hand."

### Using Action Abilities

#### Requirements
To use an action ability:
- It must be your turn (you must be the active player)
- You must control the card with the ability
- You must be able to pay all costs
- The ability must not be restricted (e.g., already used if "once per round")

#### Costs
Costs appear before the colon or arrow and must be paid to use the ability:
- **Exhaust (⏏)**: Exhaust the card or another specified card
- **Resource cost**: Exhaust resources equal to the cost
- **Discard**: Discard specified cards
- **Defeat**: Defeat specified units
- **Damage**: Deal damage to specified cards

#### Resolution
1. Announce the ability
2. Pay all costs
3. Choose targets (if required)
4. Resolve the effect
5. Resolve any triggered abilities

### Epic Actions

#### Unique Properties
- Can only be used **once per game** per instance of the ability
- After use, place an Epic Action counter on the ability as a reminder
- Epic Actions do not have inherent costs (though the effect may require conditions)

#### Epic Action on Leaders
Most leaders have an Epic Action to deploy them as Leader Units. Once used, that Epic Action cannot be used again, even if the Leader Unit is defeated and returns to the base zone.

### Once-Per-Round and Once-Per-Phase Restrictions
Some action abilities have restrictions like "Use only once per round" or "Use only once per phase."
- **Once per round**: Can only be used once per game round (from one Regroup phase to the next)
- **Once per phase**: Can only be used once per Action phase or Regroup phase

### Action Abilities on Upgrades
If you control an upgrade (even one attached to an enemy unit), you can use its action abilities as though they were on a card you control.

---

## Constant Abilities

### Definition
Constant abilities are abilities that are continuously active while the card is in play. They do not use the stack and do not trigger.

### Format
No special keyword. Constant abilities are written as statements of fact.

**Examples**:
- "This unit gets +2/+2 while attacking."
- "Your opponent's units cost 1 more to play."
- "Units you control have Sentinel."

### How Constant Abilities Work

#### Always Active
- Constant abilities are always "on" while the card is in play
- They do not need to be activated
- They apply immediately and continuously

#### No Triggering
Constant abilities do not trigger and do not use the ability queue. They simply exist as facts about the game state.

#### Layer System
When multiple constant abilities affect the same characteristic (e.g., power), apply them in layers:
1. Base value
2. Modifiers from upgrades
3. Modifiers from constant abilities
4. Temporary modifiers from effects

### Types of Constant Abilities

#### Characteristic Modifiers
**Examples**:
- "This unit gets +1/+1."
- "Units you control get +1/+0."

These abilities modify power, HP, or cost continuously.

#### Ability Grants
**Examples**:
- "Units you control have Raid 1."
- "Friendly units have Sentinel."

These abilities grant keywords or other abilities to cards.

#### Restrictions
**Examples**:
- "Your opponent's units can't attack bases."
- "This unit can't be damaged by abilities."

These abilities impose restrictions on actions or effects.

#### Permission Grants
**Examples**:
- "You may play units as though they cost 1 less."
- "You may play events from your discard pile."

These abilities allow actions that would normally be impossible.

### Constant Abilities and Timing
Because constant abilities are always active, they can create situations where effects are modified as they resolve. For example:
- "Damage dealt to this unit is reduced by 1" will apply to damage from an attack or ability as it is dealt.

---

## Event Abilities

### Definition
Event abilities are the abilities printed on event cards. They resolve when the event is played.

### Format
Event abilities are simply the text in the event's text box, with no special keyword.

**Example**: "Deal 5 damage to a unit" (from an event card)

### Playing Events
When you play an event:
1. Pay the event's cost (including aspect penalty)
2. Place the event in your discard pile
3. Resolve the event's ability completely
4. Resolve any triggered abilities (e.g., "When you play an event")

### Event Ability Resolution

#### Resolve as Much as Possible
Event abilities follow the "do as much as you can" rule:
- If part of the effect cannot be resolved, ignore that part
- Resolve the rest of the effect

**Example**: "Draw 2 cards, then discard a card." If you have no cards in your deck, you cannot draw, but you still discard.

#### Targeting Requirements
If an event requires targets and no legal targets exist, you may still play the event (it does nothing), but you must be able to pay its cost.

### Events and Triggered Abilities
When you play an event:
- The event's ability resolves first
- Then any "When you play an event" triggered abilities resolve
- Then any other triggered abilities that occurred during the event's resolution resolve

### Self-Interaction
An event that affects cards in a player's discard pile can affect itself, since it is in the discard pile when its ability resolves.

**Example**: "Return an event from your discard pile to your hand" can target the event being played, if legal.

---

## Triggered Abilities

### Definition
Triggered abilities are abilities that automatically activate when their triggering condition is met. Players do not choose when to use them—they trigger automatically.

### Format
Triggered abilities use specific keywords followed by a triggering condition:

- **When [condition]**: Triggers when the condition is met
- **When Played**: Triggers when the card is played
- **When Defeated**: Triggers when the card is defeated
- **On Attack**: Triggers during an attack (see below)

**Examples**:
- "When Played: Draw a card."
- "When Defeated: Deal 2 damage to a unit."
- "When this unit attacks: Ready this unit."
- "When you play a unit: This unit gets +1/+0 for this phase."

### Triggering Conditions

#### "When Played"
Triggers when the card is played from hand (or other zone) and enters play.
- Does not trigger for cards put into play without being played
- Does not trigger for tokens (they use "When Created" instead)

#### "When Defeated"
Triggers when the card is defeated (moves from play to discard or base zone).
- Triggers for both leader and non-leader units
- The ability resolves even though the card is no longer in play

#### "When [X] happens"
Triggers when a specified game event occurs.

**Examples**:
- "When you play an event: Draw a card."
- "When a unit is defeated: Deal 1 damage to a base."
- "When a friendly unit is dealt damage: Ready this unit."

#### "On Attack"
Special triggering condition for abilities that trigger during attacks. See Combat System for details.

### How Triggered Abilities Work

#### Automatic Triggering
When the triggering condition is met:
1. The ability automatically goes into the ability queue
2. It waits for the current action/effect to fully resolve
3. Then it resolves according to priority rules

#### Controller Resolves
The controller of the card with the triggered ability resolves that ability, even if the card has left play.

### The Ability Queue

When triggered abilities trigger, they don't resolve immediately. Instead:
1. The current action or effect fully resolves
2. All triggered abilities from that action go into a queue
3. The queue resolves according to priority rules (see `swu-timing-and-priority.md`)

### Multiple Triggered Abilities
If multiple abilities trigger from the same event:
- All abilities go into the queue
- Resolve them one at a time according to priority
- Abilities triggered during resolution of the queue join the queue

### Nested Triggers
If resolving a triggered ability causes another ability to trigger:
- The new ability joins the queue
- The current ability finishes resolving first
- Then the new ability resolves

**Example**:
1. You play a unit with "When Played: Draw a card."
2. That ability resolves, you draw a card.
3. The card you drew triggers "When this enters your hand: Deal 1 damage."
4. That ability goes into the queue and resolves next.

### Optional Triggered Abilities
Some triggered abilities include "you may" or "if you do":
- **"You may"**: The controller chooses whether to resolve the effect
- **"If you do"**: A conditional effect that only occurs if the first part was successfully resolved

**Example**: "When Played: You may deal 2 damage to this unit. If you do, draw 2 cards."
- You choose whether to deal the damage
- If you choose not to, you do not draw cards

### Triggered Abilities from Out-of-Play Cards
Some triggered abilities resolve from out-of-play zones:
- **"When Defeated"** abilities resolve from the discard pile or base zone
- **Smuggle** keyword abilities resolve from the resource zone
- These abilities still resolve normally, even though the card is not in play

---

## Keyword Abilities

### Definition
Keyword abilities are shorthand for common abilities. They appear as single words (sometimes followed by a number) and have specific rules definitions.

### Types of Keywords
- **Action Keywords**: Ambush, Coordinate, Saboteur, etc.
- **Constant Keywords**: Sentinel, Shielded, etc.
- **Triggered Keywords**: Smuggle, Raid, Bounty, etc.

### Full Rules
See `swu-keywords-complete.md` for complete rules on all keyword abilities.

### Keywords on Tokens
Keywords can be given to token units. Keywords that are triggered like "When Played" are instead triggered like "When Created" when on a token unit.

---

## Ability Modifiers and Restrictions

### Gaining and Losing Abilities

#### Gaining Abilities
Some effects grant abilities to cards:
- "Attached unit gains Sentinel"
- "Units you control have Ambush"
- "This unit gains +2/+0 and Raid 1"

When a card gains an ability:
- It has that ability as though it were printed on the card
- The ability can be used/applies as normal
- The ability can be lost if the source is removed

#### Losing Abilities
Some effects cause cards to lose abilities:
- "Target unit loses all abilities until end of phase"
- "This unit loses Sentinel"

When a card loses an ability:
- It cannot use that ability
- Constant abilities from it no longer apply
- Triggered abilities from it do not trigger

### Gaining Multiple Copies of the Same Ability
If a unit gains the same ability multiple times:
- **Keyword abilities**: Do not stack (unless they have a number)
- **Numbered keywords** (e.g., Raid 1, Raid 2): Stack additively (Raid 1 + Raid 1 = Raid 2)
- **Non-keyword abilities**: Each instance applies separately

### Can't vs May
- **"Can't"**: A restriction that prevents an action or effect
- **"May"**: An option that allows choosing whether to do something

Restrictions override permissions (see `swu-fundamentals.md` Golden Rules).

---

## Targeting and Valid Choices

### Targets
Many abilities require targets:
- **"Target unit"**: Choose a specific unit
- **"Target opponent"**: Choose an opponent
- **"Target card in a discard pile"**: Choose a specific card

#### Legal Targets
A target is legal if:
- It meets the targeting requirement (e.g., "unit" must be a unit)
- It is in the specified zone (e.g., "in play" must be in play)
- It is not protected by abilities (e.g., "can't be targeted")

#### Choosing Targets
Targets are chosen when the ability is announced (for action abilities) or when the ability begins resolving (for triggered abilities).

#### Invalid Targets on Resolution
If a target becomes invalid before the ability resolves:
- The ability still resolves
- Ignore the part of the effect that affects the invalid target
- Resolve the rest as much as possible

### Choices
Some abilities require choices:
- "Choose ground or space"
- "Choose a friendly unit or draw a card"

Choices are made as the ability resolves, not when it's announced.

---

## Ability Timing Windows

### When Action Abilities Can Be Used
- During your turn in the Action phase
- Only as your action for the turn
- Not during your opponent's turn
- Not during Regroup phase

### When Triggered Abilities Trigger
- Whenever their triggering condition is met
- During any phase
- During any player's turn
- Even during resolution of other abilities

### When Constant Abilities Apply
- Always, while the card is in play
- Applied continuously
- No activation required

---

## Common Ability Phrases

### "If You Do" and Conditional Effects
**Format**: "[Do X]. If you do, [Do Y]."

**Meaning**: You must successfully complete X to get Y. If X cannot be completed or you choose not to do X (if optional), Y does not happen.

**Example**: "Discard a card. If you do, draw 2 cards."
- If you successfully discard, you draw 2
- If you have no cards to discard, you do not draw 2

### "You May"
**Meaning**: The effect is optional. The controller chooses whether to do it.

**Example**: "You may defeat a friendly unit. If you do, draw 2 cards."
- You choose whether to defeat a unit
- If you choose not to, you don't draw cards

### "Up To"
**Meaning**: You may choose any number from 0 to the specified maximum.

**Example**: "Defeat up to 2 enemy units."
- You may defeat 0, 1, or 2 enemy units

### "Each" vs "All"
- **"Each"**: Applies to every legal target individually
- **"All"**: Applies to all legal targets as a group

**Example**: "Each player draws a card" means both players draw 1 card.

### "For Each"
**Meaning**: The effect scales based on a quantity.

**Example**: "Deal 1 damage to a unit for each resource you control."
- If you control 5 resources, deal 5 damage

---

## Ability Resolution Principles

### Do As Much As You Can
When resolving any ability:
- Resolve as much of the ability as possible
- Ignore parts that cannot be resolved
- Continue with the rest of the ability

### Sequential Resolution
Effects within an ability resolve in the order they are written:
- First sentence first
- Second sentence second
- And so on

### Simultaneous Effects
Some effects happen simultaneously:
- "Draw 2 cards" = draw both at the same time
- "Deal 2 damage to each unit" = all damage dealt simultaneously

Unless the ability specifies "one at a time" or similar.

---

## Cross-References

- **Actions**: See `swu-actions-detailed.md` for using action abilities as actions
- **Keywords**: See `swu-keywords-complete.md` for all keyword ability rules
- **Timing**: See `swu-timing-and-priority.md` for triggered ability priority and nested triggers
- **Combat**: See `swu-combat-system.md` for On Attack abilities and combat triggers
- **Effects**: See `swu-effects-and-modifiers.md` for lasting effects and modifiers
