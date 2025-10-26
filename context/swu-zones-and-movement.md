# Star Wars Unlimited - Zones and Movement

## Overview
This document covers all game zones, how cards move between zones, and the rules for entering and leaving play.

---

## Game Zones

Star Wars Unlimited has seven game zones:

### In-Play Zones (cards in these zones are "in play")
1. **Base Zone**
2. **Ground Arena**
3. **Space Arena**
4. **Resource Zone**

### Out-of-Play Zones (cards in these zones are "out of play")
5. **Deck**
6. **Hand**
7. **Discard Pile**

---

## In-Play Zones

### Base Zone

**Location**: In front of each player

**Contents**:
- Player's base (always present)
- Player's leader (always present, unless deployed as Leader Unit)
- Force token (if created)

**Rules**:
- Base is always in this zone (faceup)
- Leader starts here (Leader side faceup)
- When Leader Unit is defeated, returns here (Leader side faceup, exhausted)
- Force token is created here if instructed

**Visibility**: All cards in the base zone are visible to both players.

---

### Ground Arena

**Location**: Shared zone between players

**Contents**:
- All ground units in play
- Any Leader Units deployed to ground

**Rules**:
- Ground units are played to this arena
- Units remain here until defeated or moved by abilities
- Leader Units deploy to ground arena (ready)
- Ground units can attack other ground units or the enemy base
- Ground units cannot interact with space arena

**Arrangement**: Players typically arrange their ground units in front of their base.

**Visibility**: All units in the ground arena are visible to both players.

---

### Space Arena

**Location**: Shared zone between players (typically above ground arena)

**Contents**:
- All space units in play
- Any Leader Units deployed to space (rare, but possible if specified)

**Rules**:
- Space units are played to this arena
- Units remain here until defeated or moved by abilities
- Space units can attack other space units or the enemy base
- Space units cannot interact with ground arena

**Arrangement**: Players typically arrange their space units above their ground units.

**Visibility**: All units in the space arena are visible to both players.

---

### Resource Zone

**Location**: To the side of each player's base

**Contents**:
- Resources (cards placed facedown)

**Rules**:
- Cards are placed here facedown as resources
- Resources enter exhausted
- Resources ready during Regroup phase
- Can be exhausted to pay costs
- The **number** of resources is open information
- The **identity** of specific resources is hidden information

**Visibility**: Resources are facedown. Number and ready/exhausted status are visible. Specific identities are hidden unless revealed by an ability.

---

## Out-of-Play Zones

### Deck

**Location**: To the side of each player's base (typically to the right)

**Contents**:
- Cards remaining in the player's draw pile

**Rules**:
- Deck starts with 50+ cards (shuffled)
- Cards are drawn from the top
- Order and identity are hidden information
- Players may not rearrange or look at their deck unless an ability allows it
- When deck is empty and a card must be drawn, take 1 damage to your base per card not drawn

**Visibility**: Number of cards in deck is open information. Identity and order are hidden.

---

### Hand

**Location**: In each player's hand

**Contents**:
- Cards drawn or added to hand

**Rules**:
- Starting hand size: 6 cards
- No maximum hand size
- Cards in hand can be played, discarded, or placed as resources
- Identity is hidden from opponent

**Visibility**: Number of cards in hand is open information. Identity is hidden from opponent (but known to the hand's owner).

---

### Discard Pile

**Location**: Near each player's deck

**Contents**:
- Defeated non-leader units
- Defeated upgrades
- Played events
- Discarded cards
- Defeated resources

**Rules**:
- Cards are placed here faceup
- Order does not matter (though players often keep it stacked chronologically)
- Both players may look through either discard pile at any time
- Some abilities can play or return cards from discard pile

**Visibility**: All cards in discard piles are open information.

---

## Entering Play

### Definition
A card "enters play" when it moves from an out-of-play zone to an in-play zone, or when it is turned faceup in an in-play zone.

### How Cards Enter Play

#### Units
- **Played from hand**: Enter their designated arena (ground or space), exhausted
- **Leader Units deployed**: Enter ground arena, ready
- **Put into play by abilities**: Enter designated arena, exhausted (unless stated otherwise)

#### Upgrades
- **Played from hand**: Attach to a unit, enter play as an upgrade
- **Put into play by abilities**: Attach to eligible unit

#### Events
- Events **never** enter play (they go directly to discard pile)

#### Resources
- **Placed from hand**: Enter resource zone, exhausted, facedown
- **Smuggle**: When played via Smuggle, the resource enters play as the card type (unit, event, etc.)

### "Enters Play" Triggers
When a card enters play:
- "When Played" abilities trigger (if the card was **played**)
- "When this enters play" abilities trigger (even if not played)
- The card is considered a new instance (all previous effects are cleared)

**Key Distinction**:
- **"When Played"**: Only triggers when played from hand (or other zone by paying cost)
- **"When this enters play"**: Triggers whenever it enters play, regardless of how

---

## Leaving Play

### Definition
A card "leaves play" when it moves from an in-play zone to an out-of-play zone, or when it is turned facedown in a zone.

### How Cards Leave Play

#### Units
- **Defeated**: Move to discard pile
- **Leader Units defeated**: Flip to Leader side, move to base zone
- **Returned to hand**: Move to hand
- **Put on top/bottom of deck**: Move to deck
- **Captured**: Turned facedown, attached to capturing unit (leaves play)

#### Upgrades
- **Defeated**: Move to discard pile (or set aside if token)
- **Attached unit leaves play**: Defeated, move to discard pile
- **Detached by ability**: Defeated, move to discard pile

#### Resources
- **Defeated**: Move to discard pile
- **Returned to hand**: Move to hand
- **Played via Smuggle**: Enters play as the card type

### Effects of Leaving Play
When a card leaves play:
- **Remove all damage** from it
- **Remove all modifiers** it had (power/HP changes, gained abilities, etc.)
- **Defeat all attached upgrades** (if it's a unit)
- **Triggered abilities trigger**: "When Defeated," "When this leaves play," etc.
- **Lasting effects created by it expire**: If the card granted effects to other cards, those effects end

### Re-Entering Play
If a card leaves play and then re-enters play:
- It is considered a **new instance** of that card
- All previous history is forgotten (damage, modifiers, abilities gained, etc.)
- No connection to the previous instance

**Example**: A unit with 3 damage and +2/+2 from an effect is returned to hand, then played again. It enters play with no damage and no +2/+2 (just its base stats).

---

## Moving Between Zones

### Playing Cards (Hand → In-Play)
- Pay cost (including aspect penalty)
- Card enters designated in-play zone
- "When Played" abilities trigger

### Placing Resources (Hand → Resource Zone)
- Done during Resource phase (setup or Regroup)
- Place 1 card facedown, exhausted
- No cost, no abilities trigger

### Drawing Cards (Deck → Hand)
- Take top card of deck and add to hand
- If deck is empty, take 1 damage to base instead

### Discarding (Hand → Discard)
- Move card from hand to discard pile
- Reveal card as it's discarded

### Defeating Units (Arena → Discard)
- Move defeated non-leader unit to discard pile
- "When Defeated" abilities trigger

### Defeating Resources (Resource Zone → Discard)
- Move resource to discard pile
- Reveal card as it moves

### Returning to Hand (In-Play → Hand)
- Move card to owner's hand
- Leaves play (clear all modifiers and damage)

---

## Special Zone Rules

### Captured Cards

**Definition**: Some abilities capture cards by attaching them facedown to a unit.

**Rules**:
- Captured card is **turned facedown** (leaves play)
- Attached to the capturing unit
- **Not** in any zone (special state)
- If capturing unit leaves play, captured card enters play exhausted in its designated zone (under owner's control)

**Visibility**: Captured cards are facedown but their identity can be checked (they are out of play but their attributes are open information).

---

### Leader Zone Transitions

Leaders have unique zone transitions:

#### Leader to Leader Unit
- **Deploy action**: Flip to Leader Unit side, move to ground arena, ready
- Leader side leaves play, Leader Unit side enters play **simultaneously**

#### Leader Unit to Leader
- **Defeated**: Flip to Leader side, move to base zone, exhausted
- Leader Unit side leaves play, Leader side enters play **simultaneously**

**Key Point**: The two sides swap simultaneously, so there's no moment when the leader is not providing its aspects.

---

### Force Token

**Zone**: Base zone

**Rules**:
- Created in base zone when instructed
- A player can control only one Force token
- If instructed to create when one already exists, ignore that instruction
- Cannot leave the base zone
- Can be readied/exhausted

See `swu-advanced-rules.md` for complete Force token rules.

---

## Zone Restrictions

### Cards That Can't Leave Play

Some cards have restrictions on leaving play:

#### Leader Units
If a Leader Unit would:
- Move to any out-of-play zone (hand, deck, discard), OR
- Change control

Then it is **defeated instead** (returns to base zone as Leader side).

#### Tokens
If a token would leave play for any reason:
- **Set it aside** instead (don't place in discard pile, hand, or deck)
- It is still considered to have left play

---

## Open vs Hidden Zone Information

### Open Information (Visible to Both Players)
- Number of cards in each hand
- Number of cards in each deck
- Number of cards in each discard pile
- Contents of discard piles (identity and attributes)
- Number of resources in each resource zone
- Ready/exhausted status of resources
- All cards in play (bases, leaders, units, upgrades)
- Attributes of reverse side of leaders
- Attributes of captured cards (even though facedown)

### Hidden Information (Hidden from Opponent)
- Identity of cards in hand
- Identity of cards in deck
- Order of cards in deck
- Specific identity of facedown resources (number and ready/exhausted status are open)

---

## Common Zone Mistakes

### Mistake 1: Events Entering Play
**Incorrect**: Events are placed in front of you "in play" when played
**Correct**: Events go directly to discard pile (never enter play)

### Mistake 2: Resources Providing Aspects
**Incorrect**: Resources in resource zone provide their aspect icons
**Correct**: Only base and leader provide aspects

### Mistake 3: Captured Cards in Discard Pile
**Incorrect**: Captured cards are in the discard pile but facedown
**Correct**: Captured cards are not in any zone (special attached state)

### Mistake 4: Damage Persisting When Changing Zones
**Incorrect**: A unit returned to hand keeps its damage
**Correct**: When a card leaves play (including returning to hand), all damage is removed

### Mistake 5: Leader Unit to Hand
**Incorrect**: A Leader Unit can be returned to hand
**Correct**: If a Leader Unit would move to hand, it is defeated instead (returns to base zone)

### Mistake 6: Deck Information
**Incorrect**: You may look through your deck whenever you want
**Correct**: You may only look at or rearrange your deck when an ability specifically allows it

### Mistake 7: Discard Pile Order
**Incorrect**: Discard pile order matters and must be maintained
**Correct**: Discard pile order does not matter (though players often keep it stacked for convenience)

---

## Zone-Based Abilities

### Abilities That Work From Specific Zones

#### "When Defeated" (Resolves from Discard/Base Zone)
- Triggers when leaving play due to defeat
- Resolves even though card is no longer in play

#### "Smuggle" (Resolves from Resource Zone)
- Action ability that functions while the card is a resource
- Allows playing the card from resource zone

#### "When this card is drawn" (Triggers when entering hand)
- Some cards have abilities that trigger when drawn

#### "Play from discard pile"
- Some abilities allow playing cards directly from discard pile

---

## Shared Zones vs Player Zones

### Shared Zones
- **Ground Arena**: Both players' ground units are in the same shared zone
- **Space Arena**: Both players' space units are in the same shared zone

### Player-Specific Zones
- **Base Zone**: Each player has their own
- **Resource Zone**: Each player has their own
- **Deck**: Each player has their own
- **Hand**: Each player has their own
- **Discard Pile**: Each player has their own

---

## Cross-References

- **Fundamentals**: See `swu-fundamentals.md` for in-play vs out-of-play rules
- **Card Types**: See `swu-card-types.md` for how different card types enter/leave play
- **Actions**: See `swu-actions-detailed.md` for playing cards and moving them between zones
- **Abilities**: See `swu-abilities-system.md` for triggered abilities when entering/leaving play
- **Setup**: See `swu-setup-and-game-flow.md` for initial zone setup
