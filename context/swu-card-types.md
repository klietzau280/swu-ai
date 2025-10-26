# Star Wars Unlimited - Card Types

## Overview
This document provides a complete reference for all card types in Star Wars Unlimited, including Base, Event, Leader, Unit, Upgrade, and all Token types. Each section covers the complete rules for how these cards function.

---

## Base

### Definition
A base is a type of card representing a location in Star Wars. Each base has a name, trait(s), HP value, and aspect icon. Some bases also have abilities.

### Deck Requirements
- Each player's deck must have **exactly 1 base**
- Bases are considered part of a deck for deckbuilding but not during gameplay
- Each base begins the game in its owner's base zone

### Aspect Provision
A base provides its aspect icon for the purpose of playing cards and avoiding aspect penalties.

### Base Construction Abilities
Some bases have abilities that affect deck construction. When constructing a deck using such a base, the base's text overrides the typical limitations on deck construction, regardless of format.

### Damage and HP
- Bases can be dealt damage through abilities and enemy attacks
- Unless prevented by an ability, any unit can attack an enemy base directly
- When a unit attacks a base, the unit remains in the arena it attacked from
- A base's HP value is printed in the top left corner of the card

### Healing
- Some abilities heal damage from a base, such as the Restore keyword
- A base cannot be healed beyond its HP value
- If a base would be healed in excess of its HP, heal as much damage as possible instead

### Defeat
- A base is defeated when it has damage on it equal to or greater than its HP (when it has 0 remaining HP)
- When a base is defeated, its owner **immediately loses the game** and their opponent **immediately wins the game**
- A player cannot resolve actions, abilities, or effects once their base's remaining HP reaches 0

---

## Event

### Definition
An event is a type of card that represents a one-time action or effect. Each event has a name, cost, trait(s), and ability. An event may also have aspect icons.

### Playing Events
To play an event:
1. Pay its cost (following any additional costs or play restrictions in effect)
2. Place it in its owner's discard pile
3. Resolve the event's ability

### Zone Movement
- When played, an event moves **directly from the player's hand to their discard pile**
- Events **never enter play**
- A player may place the event in front of them while resolving its ability, but the event is considered to be in their discard pile for the purposes of abilities and effects

### Self-Interaction
An event that affects cards in a player's discard pile **can affect itself**.

### Resolution
- An event ability must be resolved as completely as possible
- Any part of the event ability that cannot be resolved is ignored
- A player may play an event even if none of that event's ability can be resolved

### Triggering Other Abilities
If a triggered ability has the triggering condition "When you play an event," the event ability must be resolved as completely as possible **before** resolving the triggered ability.

### Playing from Discard Pile
If an event is played from a discard pile:
- It is considered to re-enter that discard pile for the purpose of being "played"
- Once played, the card is considered a new copy of that event

---

## Leader

### Definition
A leader is a double-sided card with:
- One or more horizontal **"Leader" sides** (the side that starts faceup)
- In most cases, a vertical **"Leader Unit" side** (deployed version)

Each side of a leader has:
- Two aspect icons
- A name
- Subtitle
- Trait(s)
- Abilities

### Deck Requirements
- Each player's deck must have **exactly 1 leader**
- Leaders are considered part of a deck for deckbuilding but not during gameplay
- Each leader begins the game in the base zone with its Leader side faceup

### Aspect Provision
A leader provides its aspect icons for the purpose of playing cards and avoiding aspect penalties.

### Dual Sides
- A leader may have different abilities on its Leader side and Leader Unit side
- Only the **faceup side** of a leader card is considered to be "in play"
- Only abilities on the faceup side can be used at a given time

### Deploying a Leader

#### Deployment as a Unit
Most leaders have an Epic Action or Action ability on their Leader side that can be used to deploy them:
- A leader may be deployed **regardless of whether it is ready or exhausted**
- When deployed as a unit:
  - Flip it to its Leader Unit side
  - Move it to the **ground arena, ready**
  - It is considered **deployed, not played**
  - The Leader side leaves play and the Leader Unit side enters play **simultaneously**
  - The leader is now a unit in play: it can attack, be attacked, and use the abilities on its Leader Unit side

#### Deployment as an Upgrade
Some leaders can deploy as upgrades on units:
- Flip it to its Leader Unit side
- Attach it to an eligible unit in either arena
- It is considered **deployed, not played**
- The Leader side leaves play and the Leader Unit side enters play as an upgrade **simultaneously**
- That leader is now a **Leader Upgrade** in play
- It may modify the power or HP of the attached unit or give the attached unit abilities
- It may be removed by any effect that removes an upgrade

#### Non-Deploy Entry
If a leader flips and enters play through a non-deploy ability:
- It is **not** considered deployed or played
- While in play, it is still a Leader Unit or Leader Upgrade as described above

### Leader Unit Defeat
When a Leader Unit or Leader Upgrade is defeated:
- Flip it to its Leader side
- Move it to its owner's base zone, **exhausted**
- The Leader Unit side leaves play and the Leader side enters play **simultaneously**
- If the leader previously used its Epic Action to deploy, place an epic action counter on its Epic Action ability to show it cannot be used again for the rest of the game
- Any other abilities on its Leader side can still be used

### Leader Unit Zone Restrictions
If an ability would cause a Leader Unit to:
- Move to an out-of-play zone for any reason, OR
- Change control for any reason

Then it is **defeated instead** (and returns to base zone as described above).

### Leader Unit Upgrades
Some upgrades have abilities that make the attached unit a Leader Unit:
- The attached unit is considered a Leader Unit for all abilities that refer to "leader" or "non-leader" units
- The unit does **not** provide its aspect icons
- When the attached unit is defeated, it is placed in the discard pile (not returned to base zone)

### Leader Unit Cost
Each leader's Leader Unit side has a printed cost, which is treated as the "cost" of that Leader Unit, even if no resources are spent to deploy it. Card abilities that affect cards with a specific cost can also affect a Leader Unit in play with that cost.

---

## Unit

### Definition
A unit is a type of card depicting a Star Wars character or vehicle. Each unit has:
- Name
- Cost
- Power
- HP
- Trait(s)
- Arena type (ground or space)

A unit may also have:
- Subtitle
- Aspect icons
- Abilities
- A unique icon (◆) before its name

### Playing Units
To play a unit:
1. Pay its cost (following any additional costs or play restrictions in effect)
2. Place the unit in its designated arena (ground or space)

### Entering Play
- A unit enters play **exhausted** (non-leader units)
- Leader Units enter play **ready** when deployed
- Units remain in play until defeated

### Defeat
A unit is defeated when:
- It has no remaining HP (damage on it equal to or greater than its HP), OR
- An ability defeats it directly

When a non-leader unit is defeated:
- It is moved to its owner's discard pile
- The unit's abilities are no longer considered active (though some delayed effects may still be active)
- The unit loses all abilities and modifiers it was given by effects while in play

### Leader Units
Leader Units have the same rules as non-leader units, **except**:
- They are **deployed** instead of being played
- They are **returned to the base zone** instead of being discarded when defeated

See the Leader section for complete Leader Unit rules.

### Units as Upgrades
Some units can also attach to units as upgrades:
- If an ability causes a unit in play to be attached as an upgrade:
  - All damage is removed from that unit
  - All upgrades on that unit are defeated
- While a unit is attached to another unit as an upgrade, it is considered an **upgrade and not a unit** for all purposes

---

## Upgrade

### Definition
An upgrade is a type of card that attaches to a unit. Each upgrade has:
- Name
- Cost
- Trait(s)
- Power modifier (affects attached unit's power)
- HP modifier (affects attached unit's HP)

An upgrade may also have:
- Aspect icons
- Abilities
- A unique icon (◆) before its name

### Playing Upgrades
To play an upgrade:
1. Pay the upgrade's cost (following any additional costs or play restrictions in effect)
2. Attach it to a unit in play

When attaching an upgrade, tuck the upgrade halfway under the unit so that the upgrade's ability and modifiers can be seen clearly.

### Attachment Restrictions

#### Default Restriction
All upgrades have attachment restrictions that restrict how they can be played and attached. If an upgrade doesn't have a printed attachment restriction, it inherently has the attachment restriction: **"Attach to a unit."**

#### Specific Restrictions
An upgrade may have a more specific attachment restriction (e.g., "Attach to a friendly unit."). An upgrade **cannot be played** if there is no unit in play to which the upgrade can attach.

#### Eligibility
A unit is considered **"eligible"** for an upgrade if that upgrade can attach to it, accounting for its attachment restrictions. A unit's eligibility is only checked as the upgrade is being played or attached. If an upgrade attaches to a unit that later becomes ineligible for that upgrade, the upgrade **remains attached** to that unit.

#### Non-Upgrade Cards as Upgrades
While a non-upgrade card is attached as an upgrade, it is considered to have an attachment restriction including any attributes specified by the ability that attached it as an upgrade. If the card ceases to be in play as an upgrade, it loses this attachment restriction.

**Example**: A card with Piloting specifies that if the card is played as an upgrade, it must be played on a friendly Vehicle unit. If a player uses Piloting to play a card as an upgrade, that upgrade has the attachment restriction: "Attach to a friendly Vehicle unit."

**Example**: Phantom II (JTL #050) has an action ability that lets you attach it as an upgrade to The Ghost. If a player uses this ability to attach Phantom II as an upgrade, that upgrade has the attachment restriction: "Attach to The Ghost."

#### Override Abilities
Some unit abilities may override an upgrade's attachment restriction for the purposes of attaching that upgrade to that unit.

**Example**: Millennium Falcon: Get Out and Push (JTL #249) has the ability: "You may play or deploy one additional Pilot on this unit." This ability overrides the standard attachment restriction for Pilots that they must attach to a unit without a Pilot on it.

### Attachment Capacity
- There is **no limit** to the number of upgrades that can be attached to a unit
- An upgrade can only attach to one unit at a time

### Friendly vs Enemy Units
- Upgrades may be played on friendly units or enemy units
- If a player plays an upgrade onto an enemy unit, that player **still controls the upgrade**
- If that upgrade gives abilities to the attached unit, the **unit's controller** resolves those abilities

### Attachment Mechanics
When an upgrade is attached to a unit:
- The unit also is attached to that upgrade
- If an upgrade detaches from a unit, the unit also detaches from that upgrade

### Power and HP Modifiers
Each upgrade has a power modifier and HP modifier:
- A unit's power and HP are **cumulatively modified** by each upgrade attached to it

**Example**: If a unit originally has 1 power and 3 HP, then receives two Experience token upgrades, those upgrades will modify that unit's power and HP positively, resulting in the unit having 3 power and 5 HP.

### Giving Abilities to Units

#### Gains Keyword
Some upgrades give abilities to the unit they're attached to. If an upgrade's text box uses the phrase **"attached unit gains _,"** the text following "gains" is considered an ability that the attached unit has while the upgrade is attached to it, and such an ability can be lost, ignored, or affected by other abilities.

**Example**: Protector (SOR #057) has the text "Attached unit gains Sentinel" in its text box. The unit Protector is attached to is considered to have the Sentinel keyword while Protector is attached to it. If Protector is defeated, the attached unit immediately loses Sentinel. Additionally, the attached unit's opponent could play SpecForce Soldier (SOR #140) and cause the attached unit to lose Sentinel for the phase.

#### Multiple Copies of Same Ability
If a unit has multiple attached upgrades that give the same ability, it gains that ability multiple times. Keyword abilities do **not "stack"** (meaning, the card does not gain any additional effects) unless those keywords are followed by a numeral.

#### Abilities That Don't Use "Gains"
Some upgrades have abilities that affect the unit they're attached to, but do **not** give the attached unit an ability. Such abilities refer to the attached unit but do not use the phrase "attached unit gains."

**Example**: Entrenched (SOR #072) has the ability: "Attached unit can't attack bases." This ability affects the attached unit, but it is not an ability given to the unit. If the attached unit loses all abilities (such as by Force Lightning, SOR #138), the ability on Entrenched would still be in effect.

### Defeat
An upgrade is defeated when:
- The unit it is attached to leaves play, OR
- An ability defeats it directly

When an upgrade is defeated:
- The attached unit loses all power, HP, and abilities given to it by the upgrade
- The upgrade is placed in its owner's discard pile

### Token Upgrades
Some upgrades are also tokens and have the "token upgrade" card type. Token upgrades follow the same rules for upgrades outlined above, **except**:
- They are put into play differently
- They are set aside when defeated (not placed in discard pile)

### Upgraded Status
A unit is considered **"upgraded"** while it has at least one upgrade attached to it.

### Reattachment
An upgrade is always considered attached to a unit while in-play. If an ability attaches an upgrade that is already in-play to a new unit, it is considered to **detach from the first unit and attach to the new unit simultaneously**.

---

## Tokens

### General Token Rules

#### Definition
A token is a type of card that doesn't start the game in a player's deck. If a token has a second type, such as a "token upgrade" or "token unit," it has the same formatting as and is governed by the same rules as its non-token card type. If it doesn't have a second type, the token is clarified with a subtype (e.g., "Force Token"), which indicates that the token functions according to special rules.

#### Setup
Tokens are set aside at the start of the game. They cannot be shuffled into decks, discarded, or enter out-of-play zones.

#### Creation vs Playing
- Tokens are **"created"** rather than **"played"**
- This means they don't trigger abilities that depend on a card being played
- Tokens are still considered to enter play when created and leave play when defeated

#### Cost
Tokens are considered to have a **cost of 0**.

#### Keywords on Token Units
- Keywords can be given to token units and apply as they would to a normal unit
- Keywords that are triggered like a "When Played" ability are instead triggered like a **"When Created"** ability when on a token unit

#### Zone Restrictions
Tokens **cannot enter out-of-play zones** such as a player's hand or discard pile. If a token would leave play for any reason, **set it aside**. It is still considered to have left play.

#### Availability
- There is **no limit** on tokens available to a player
- A player may substitute any available object (such as dice) for a token

---

### Experience Token

**Type**: Token Upgrade
**Trait**: LEARNED
**Modifiers**: +1 power and +1 HP

#### Definition
An Experience token is an upgrade with the LEARNED trait that gives the unit it is attached to +1 power and +1 HP.

#### Multiple Experience Tokens
If a unit has multiple Experience tokens attached, it will receive bonus power and bonus HP from **each** Experience token.

#### Creation
When an ability instructs a player to **"give an Experience token to a unit,"** they take an Experience token that has been set aside and attach it to that unit.

---

### Shield Token

**Type**: Token Upgrade
**Trait**: ARMOR
**Modifiers**: +0 power and +0 HP
**Ability**: "If damage would be dealt to attached unit, prevent that damage. If you do, defeat a Shield token on it."

#### Definition
A Shield token is an upgrade with the ARMOR trait that gives the unit it is attached to +0 power and +0 HP and has damage prevention text.

#### Multiple Shield Tokens
If a unit has multiple Shield tokens attached to it, only **one** Shield token is defeated per instance of damage.

#### Creation
When an ability instructs a player to **"give a Shield token to a unit,"** they take a Shield token that has been set aside and attach it to that unit.

---

### Battle Droid Token

**Type**: Token Unit
**Arena**: Ground
**Traits**: SEPARATIST, DROID, TROOPER
**Aspect**: Villainy (◆)
**Stats**: 1 power / 1 HP

#### Definition
A Battle Droid token is a ground unit with the SEPARATIST, DROID, and TROOPER traits that has a Villainy aspect icon, 1 power, and 1 HP.

---

### Clone Trooper Token

**Type**: Token Unit
**Arena**: Ground
**Traits**: REPUBLIC, CLONE, TROOPER
**Aspect**: Heroism (◇)
**Stats**: 2 power / 2 HP

#### Definition
A Clone Trooper token is a ground unit with the REPUBLIC, CLONE, and TROOPER traits that has a Heroism aspect icon, 2 power, and 2 HP.

---

### TIE Fighter Token

**Type**: Token Unit
**Arena**: Space
**Traits**: VEHICLE, FIGHTER
**Aspect**: Villainy (◆)
**Stats**: 1 power / 1 HP

#### Definition
A TIE Fighter token is a space unit with the VEHICLE and FIGHTER traits that has a Villainy aspect icon, 1 power, and 1 HP.

---

### X-Wing Token

**Type**: Token Unit
**Arena**: Space
**Traits**: VEHICLE, FIGHTER
**Aspect**: Heroism (◇)
**Stats**: 2 power / 2 HP

#### Definition
An X-Wing token is a space unit with the VEHICLE and FIGHTER traits that has a Heroism aspect icon, 2 power, and 2 HP.

---

### Force Token

**Type**: Token (Special)
**Name**: The Force
**Subtype**: Force Token
**Traits**: None
**Location**: Base zone

#### Definition
A Force token is a type of token with name "The Force," subtype "Force Token," and no traits.

#### Creation and Control
- A player's Force token is created in their base zone
- A player **can't control more than one Force token**
- If a player is instructed to create their Force token when they already control their Force token, they ignore that part of the ability

See `swu-advanced-rules.md` section on "The Force" for complete mechanics.

---

## Cross-References

- **Zones**: See `swu-zones-and-movement.md` for complete zone rules
- **Playing Cards**: See `swu-actions-detailed.md` for step-by-step "Play a Card" action
- **Abilities**: See `swu-abilities-system.md` for complete ability rules
- **Keywords**: See `swu-keywords-complete.md` for all keyword abilities
- **Upgrades and Attachments**: See `swu-upgrades-attachments.md` for detailed upgrade mechanics
- **The Force**: See `swu-advanced-rules.md` for complete Force token mechanics
