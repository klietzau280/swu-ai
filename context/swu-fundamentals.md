# Star Wars Unlimited - Fundamentals

## Overview
This document covers the foundational concepts that underpin all Star Wars Unlimited gameplay. These are the core rules that apply to every interaction in the game.

---

## Golden Rules

### Card Precedence
If card text directly contradicts the rules, the card text takes precedence. This applies to all game rules unless the card specifically states otherwise.

### Do as Much as You Can
While resolving a card ability, resolve as much of the ability as possible and ignore any parts that cannot be resolved. This means:
- Partial resolution is acceptable
- If some targets are invalid, affect the valid ones
- If you can't complete an effect, move to the next part

**Important exception**: You may choose to resolve abilities involving hidden information as though you have fewer options than you really do (e.g., choosing not to reveal a card from your hand even if you have one).

### Restrictions Override Permissions
In any conflict between a restrictive ability ("can't") and a permissive ability ("can" or "may"), the restriction wins.

**Examples**:
- If a unit "can attack bases" but another ability says it "can't attack bases," it cannot attack bases
- If an ability gives a unit "may ready" but another says it "can't ready," it cannot ready

**Special exceptions**:
- **Sentinel** always works: Even if a unit has "can't be attacked," Sentinel overrides this
- **Unpreventable damage** always deals damage: Even if a unit has "can't be damaged," unpreventable damage is still dealt

---

## Ownership and Control

### Ownership
**Definition**: A player is the owner of all cards that started the game in their deck, including:
- Their leader
- Their base
- All units, events, and upgrades in their starting deck
- Resources they've placed from their hand

**Key rule**: Ownership never changes during the game.

### Control
**Definition**: A player is the controller of all cards they put into play, including:
- Their base
- Their leader (current faceup side)
- Resources in their resource zone
- Units and upgrades they play
- Any cards they take control of via abilities

**Control can change** through:
- "Take control" abilities
- Cards returning to owners when defeated

### Controller Privileges and Responsibilities
The controller of a card:
- **Can** resolve action abilities on it
- **Can** attack with it (if it's a unit)
- **Can** affect it with abilities targeting "friendly" cards
- **Must** resolve triggered abilities on it
- **Must** make choices for abilities on it

### Upgrades on Enemy Units
A player may play an upgrade onto an enemy unit. That player:
- Still controls the upgrade
- Remains the controller until the upgrade leaves play
- Resolves action abilities on the upgrade
- Resolves triggered abilities on the upgrade

**However**: If the upgrade gives abilities to the attached unit, the unit's controller resolves those abilities.

### Token Upgrades
A player owns and controls any token upgrades attached to units they control.

---

## Friendly and Enemy

### Friendly Cards
A card is "friendly" to a player if that player controls it.

### Enemy Cards
A card is "enemy" to a player if their opponent controls it.

### Implications
Abilities that affect "friendly" or "enemy" cards only affect cards based on the current controller, not the owner.

---

## Ready and Exhausted

### Ready Status
A card is "ready" when it is turned upright (vertical orientation).

### Exhausted Status
A card is "exhausted" when it is turned sideways (rotated 90 degrees).

### Entering Play
- Non-leader units enter play **exhausted**
- Leader units enter play **ready** (when deployed)
- Resources enter play **exhausted**
- Upgrades are neither ready nor exhausted

### Readying Cards
Exhausted cards ready during the regroup phase or through certain abilities.

### Exhausting for Costs
**To attack**: A ready unit must exhaust when starting an attack
**To pay action ability costs**: If an ability has the exhaust icon (⏏︎) in its cost, exhaust the card
**To pay resource costs**: Exhaust ready resources equal to the cost

**Restriction**: An exhausted unit cannot attack or be used to pay costs requiring exhaust.

### Pointless Readying/Exhausting
- A ready card can be chosen for a readying effect, but it doesn't change orientation and is not considered "readied" for "if you do" effects
- An exhausted card can be chosen for an exhausting effect, but it doesn't change orientation and is not considered "exhausted" for "if you do" effects

---

## In-Play and Out-of-Play

### In-Play Zones
Cards in these zones are "in play" and can affect the game:
1. **Base Zone** (each player's base and leader)
2. **Ground Arena** (shared zone for ground units)
3. **Space Arena** (shared zone for space units)
4. **Resource Zone** (each player's resources)

**Important**: Only the faceup side of cards in these zones is "in play." Facedown sides (like resources) are out-of-play.

### Out-of-Play Zones
Cards in these zones are "out of play" and cannot affect the game unless explicitly stated:
1. **Deck** (each player's draw pile)
2. **Hand** (each player's hand of cards)
3. **Discard Pile** (each player's discard pile)

**Exception**: Abilities can resolve from out-of-play zones if they explicitly state they can (e.g., "When Defeated" abilities, Smuggle abilities).

### Entering Play
A card enters play when:
- It moves from an out-of-play zone to an in-play zone
- It is turned faceup (e.g., resource with Smuggle)

**Key rule**: Whenever a card enters play, it is considered a new copy of that card.

### Leaving Play
A card leaves play when:
- It moves from an in-play zone to an out-of-play zone
- It is turned facedown (e.g., captured)

**Effects**:
- Loses all modifiers and abilities gained while in play
- Defeated upgrades trigger
- Some delayed effects may persist

---

## Play Area

### Definition
A player's "play area" consists of:
- Cards in their base zone (base and leader)
- Cards in their resource zone
- Units they control in the arenas
- Upgrades attached to units they control

### Exception
Upgrades a player controls attached to enemy units are **not** in that player's play area—they're in the unit controller's play area.

### No Limit
There is no limit to the number of cards a player can control in their play area.

---

## Open and Hidden Information

### Open Information
Information any player is entitled to know:
- Attributes of faceup cards in play (power, HP, abilities, modifiers)
- Number of counters on cards
- Number of cards in each player's hand, deck, and discard pile
- Attributes of cards in discard piles
- Attributes of the reverse side of leaders and captured cards
- Number of ready and exhausted resources (not which specific cards)
- Ownership of resources (if opponent-owned)

**Rule**: A player cannot refuse to disclose or prevent access to open information.

### Hidden Information
Information with restrictions on who can know it:
- Cards in a player's hand (hidden from opponent)
- Cards in a player's deck (order and identity)
- Specific identity of facedown resources (hidden from opponent)
- Cards being searched (unless revealed)

### Viewing Hidden Information
Players may only view hidden information when:
- It's their own hidden information
- An ability specifically allows it

### Hidden Information and Choices
A player may choose to resolve actions or abilities involving hidden information as though they have fewer options than they really do, **but must still change the game state** when taking an action.

**Examples**:
- Searching for a card: May choose to fail even if valid targets exist
- Playing from hand: May exhaust a leader ability to "play a unit costing 3 or less" even without one, because exhausting the leader changes game state

---

## Game State

### Definition
The game state consists of:
- Each card's current zone
- Each card's controller
- Each card's attributes (including modifiers)
- Each card's status (ready/exhausted, faceup/facedown)
- Initiative counter's controller and status
- Status of open and hidden information
- Status of active lasting and delayed effects
- Status of Epic Actions (used/unused)

### Changing the Game State
Any action, ability, or cost payment that changes any element above is considered changing the game state.

### State-Change Requirement
A player **must** change the game state when taking any action other than passing. If a chosen action would not change the game state, choose a different action or pass.

### Examples of State Changes
- Paying a cost (exhausting resources/cards)
- Drawing or discarding cards
- Readying or exhausting cards
- Damaging or healing cards
- Looking at, searching, or revealing cards
- Changing a card's zone
- Modifying power or HP
- Creating lasting or delayed effects
- Taking the initiative
- Using an Epic Action
- Using a once-per-round/phase ability

### Non-Examples
A player cannot exhaust a resource when not paying a cost—there's no identifiable cause for the state change.

---

## Game State Maintenance

Certain situations require **immediate resolution** and take priority over triggered abilities or action steps. If any arise, resolve them immediately in this order:

### Priority Order
1. **Base Defeat Check**: If a base has 0 remaining HP, its owner loses immediately
2. **Uniqueness Check**: If a player controls multiple copies of the same unique card (same name and subtitle), that player chooses and defeats copies until only one remains
3. **Unattached Upgrade Check**: If an upgrade is no longer attached to a unit, defeat that upgrade
4. **Captured Unit Check**: If a unit guarding a captured unit leaves play, the captured unit enters play exhausted under its owner's control
5. **Zero HP Check**: If a unit has 0 remaining HP, defeat it immediately

---

## Active Player

### Definition
The "active player" is the player currently taking an action during the action phase.

### During Action Phase
- The first active player is whoever has the initiative at the start of the round
- After that player takes an action, their opponent becomes active
- Players alternate being active until both pass consecutively

### Outside Action Phase
If no player is taking an action (e.g., during regroup phase), the player with the initiative counter is considered the active player.

---

## Actions

### Five Possible Actions
During the action phase, on their turn, a player may take one of these actions:
1. **Play a Card** (from hand or other zone if allowed)
2. **Attack With a Unit** (exhaust unit, choose target)
3. **Use an Action Ability** (pay cost, resolve effect)
4. **Take the Initiative** (take and flip counter, then pass)
5. **Pass** (declare passing, do nothing)

See `swu-actions-detailed.md` for complete rules on each action.

---

## Responsibility for Defeating Units

Some abilities care about which player was responsible for defeating a unit. Determine responsibility in this order (stop at the first that applies):

### Order of Responsibility
1. **Player directly instructed to defeat**: If an ability says "defeat a unit" or uniqueness rule applies, that player is responsible
2. **Damage from controlled unit**: If defeated by damage from a unit a player controls, that player is responsible
3. **Controlled ability**: If defeated by an ability a player controls, that player is responsible
4. **Regroup phase or expiring effect**: If defeated during regroup or when an effect expires, no player is responsible
5. **HP modifier**: If defeated by having 0 remaining HP, the player whose ability or effect most recently changed its remaining HP is responsible
6. **Active player**: If none of the above apply, the active player is responsible

---

## Additional Core Concepts

### Abilities Must Resolve
An ability must resolve once triggered unless it includes "you may." Even if the ability has no effect, it still resolves.

### Controllers Resolve Their Abilities
The player who controls a card with an ability resolves that ability, makes choices for it, and determines targeting.

### Simultaneous vs Sequential
- Multiple cards drawn: Simultaneous (unless "one at a time")
- Multiple cards discarded: Simultaneous (unless "one at a time")
- Damage dealt to multiple units: Simultaneous
- Damage dealt to one unit multiple times: Sequential

### "You" Reference
Whenever a card says "you," it refers to its controller.

---

## Cross-References

- **Zones**: See `swu-zones-and-movement.md` for detailed zone rules
- **Actions**: See `swu-actions-detailed.md` for step-by-step action resolution
- **Abilities**: See `swu-abilities-system.md` for ability types and triggering
- **Game Flow**: See `swu-setup-and-game-flow.md` for rounds and phases
