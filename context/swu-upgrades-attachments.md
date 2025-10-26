# Star Wars Unlimited - Upgrades and Attachments

## Overview
This document provides comprehensive rules for upgrades, attachment mechanics, how upgrades modify units, and all special attachment scenarios.

---

## Upgrade Basics

### What is an Upgrade?
An upgrade is a type of card that attaches to a unit in play. Upgrades modify the attached unit's power, HP, and may grant abilities.

### Upgrade Components
Every upgrade has:
- **Name**
- **Cost**
- **Trait(s)**
- **Power modifier** (e.g., +2, +0, -1)
- **HP modifier** (e.g., +2, +0, -1)

Upgrades may also have:
- **Aspect icons**
- **Abilities** (action, constant, triggered)
- **Unique icon** (◆)
- **Attachment restriction**

---

## Playing Upgrades

### Step-by-Step: Playing an Upgrade

1. **Announce**: Declare you are playing an upgrade from hand
2. **Check restrictions**: Verify there is an eligible unit to attach to
3. **Calculate cost**: Printed cost + aspect penalty + any additional costs
4. **Pay cost**: Exhaust resources equal to the total cost
5. **Choose target**: Select an eligible unit in play
6. **Attach**: Tuck the upgrade under the unit (showing modifiers and abilities)
7. **Apply modifiers**: The unit's power and HP are immediately modified
8. **Trigger abilities**: "When Played" abilities trigger (if any)

### Attachment Restriction
Every upgrade has an attachment restriction that determines which units it can attach to.

#### Default Restriction
If an upgrade has no printed restriction, it has the inherent restriction: **"Attach to a unit."**

#### Specific Restrictions
Upgrades may have more specific restrictions:
- "Attach to a friendly unit"
- "Attach to a VEHICLE unit"
- "Attach to a non-leader unit"
- "Attach to a space unit"

### Eligible Units
A unit is **eligible** for an upgrade if:
- It meets the upgrade's attachment restriction
- It is in play
- The upgrade can legally attach to it

**Key Point**: Eligibility is only checked **when the upgrade is being played or attached**. If a unit later becomes ineligible, the upgrade remains attached.

### Multiple Upgrades
- There is **no limit** to the number of upgrades that can be attached to a single unit
- Each upgrade modifies the unit cumulatively

---

## Attachment Mechanics

### How Attachment Works
When an upgrade is attached to a unit:
- The upgrade is tucked partially under the unit card
- The upgrade's power/HP modifiers are applied
- The upgrade's abilities are active
- The unit is also considered "attached to" the upgrade (reciprocal relationship)

### Attachment is Reciprocal
- When an upgrade attaches to a unit, the unit also attaches to that upgrade
- When an upgrade detaches from a unit, the unit also detaches from that upgrade

### Staying Attached
An upgrade remains attached to a unit as long as:
- The unit remains in play
- The upgrade is not defeated by an ability
- No ability detaches or moves the upgrade

---

## Power and HP Modifiers

### How Modifiers Work
Each upgrade has two modifiers:
- **Power modifier**: Added to unit's power
- **HP modifier**: Added to unit's HP

**Format**: Written as "+X/+Y" or "-X/-Y"
- First number is power modifier
- Second number is HP modifier

**Examples**:
- +2/+2: Increases power by 2 and HP by 2
- +3/+0: Increases power by 3, no HP change
- +0/+3: No power change, increases HP by 3
- -1/+2: Decreases power by 1, increases HP by 2

### Cumulative Modifiers
If a unit has multiple upgrades, all modifiers are applied cumulatively:

**Example**: A 3/4 unit has:
- Upgrade A: +1/+1
- Upgrade B: +2/+0
- Total: 3+1+2 = 6 power, 4+1 = 5 HP → The unit is 6/5

### Negative Modifiers
Some upgrades have negative modifiers:
- Power can be reduced to 0 or negative (unit deals no damage)
- HP can be reduced to 0 or negative (unit is defeated)

**Example**: A 2/2 unit receives an upgrade with +3/-3. It becomes 5 power, but -1 HP (0 remaining HP) and is immediately defeated.

### Modifiers and Remaining HP
When an HP modifier is applied or removed, the unit's **remaining HP** changes:
- **Positive modifier**: Increases remaining HP by that amount
- **Negative modifier**: Decreases remaining HP by that amount
- If remaining HP becomes 0 or less, the unit is defeated

**Example**: A 3/3 unit with 2 damage (1 remaining HP) receives +0/+2 from an upgrade. Its HP becomes 5, and remaining HP becomes 3.

---

## Abilities on Upgrades

### Types of Abilities
Upgrades can have:
- **Action abilities**: Can be used by the upgrade's controller
- **Constant abilities**: Always active while attached
- **Triggered abilities**: Trigger automatically when conditions are met

### Who Resolves Upgrade Abilities

#### Abilities Controlled by Upgrade Owner
If an upgrade has action abilities or triggered abilities in its text box, the **controller of the upgrade** resolves those abilities.

#### Abilities Given to the Attached Unit
If an upgrade grants abilities to the attached unit (using "attached unit gains"), the **controller of the unit** resolves those abilities.

### "Attached Unit Gains [Ability]"

**Phrase**: "Attached unit gains _____"

**Meaning**: The text following "gains" is considered an **ability that the attached unit has**. This ability:
- Can be used by the unit's controller
- Can be lost if the unit loses abilities
- Can be affected by other abilities that affect unit abilities

**Example**: "Attached unit gains Sentinel."
- The unit now has Sentinel
- It functions as if Sentinel were printed on the unit
- If the upgrade is defeated, the unit loses Sentinel

### Abilities That Don't Use "Gains"

Some upgrades have abilities that affect the attached unit but do **not** give the unit an ability:

**Example**: "Attached unit can't attack bases."

This is an ability of the upgrade (not the unit), so:
- Even if the unit "loses all abilities," this restriction still applies
- The upgrade's controller does not resolve this (it's a constant effect)

---

## Friendly vs Enemy Units

### Playing Upgrades on Enemy Units
You may play an upgrade on an **enemy unit** if the attachment restriction allows it:
- You still **control the upgrade**
- The upgrade is in the enemy unit's play area
- You resolve the upgrade's action and triggered abilities
- If the upgrade gives abilities to the unit, the unit's controller resolves those

**Example**: You play an upgrade on an enemy unit. The upgrade has "Action: Draw a card." On your turn, you may use this action ability (you control the upgrade). If the upgrade says "Attached unit gains Sentinel," the unit gains Sentinel (and your opponent controls the unit and its Sentinel ability).

---

## Upgrade Defeat

### When Upgrades Are Defeated
An upgrade is defeated when:
1. **The attached unit leaves play** (for any reason), OR
2. **An ability defeats the upgrade directly**

### What Happens When an Upgrade Is Defeated
1. **Detach from unit**: The upgrade detaches from the unit
2. **Remove modifiers**: The unit immediately loses the upgrade's power/HP modifiers
3. **Remove granted abilities**: The unit loses abilities granted by the upgrade
4. **Move to discard pile**: The upgrade is placed in its owner's discard pile

**Token upgrades**: Set aside instead of moving to discard pile.

### Checking for Defeat After Upgrade Removal
When an upgrade with an HP modifier is defeated:
- The unit's remaining HP decreases
- Check immediately: Does the unit now have 0 remaining HP?
- If yes, defeat the unit

**Example**: A 3/3 unit with 2 damage (1 remaining HP) has an upgrade giving +0/+2. If the upgrade is defeated, the unit's HP returns to 3 (remaining HP becomes -1), and the unit is defeated.

---

## Special Upgrade Scenarios

### Units as Upgrades

Some abilities cause **units** to be attached as upgrades:

**Example**: Piloting keyword allows playing a unit as an upgrade on a VEHICLE.

When a unit becomes an upgrade:
- It is considered an **upgrade, not a unit**
- Its power/HP become modifiers on the attached unit
- All damage is removed from it
- All upgrades on it are defeated
- It follows all upgrade rules

---

### Non-Upgrade Cards as Upgrades

When a non-upgrade card is attached as an upgrade:
- It gains an **attachment restriction** based on the ability that attached it
- It is considered an upgrade while attached
- If it leaves play as an upgrade, it loses the attachment restriction

**Example**: Phantom II (a unit) has an ability to attach as an upgrade to The Ghost. While attached, it is an upgrade with the attachment restriction "Attach to The Ghost."

---

### Reattaching Upgrades

Some abilities move an upgrade from one unit to another:

**Rules**:
- The upgrade **detaches from the first unit** and **attaches to the new unit simultaneously**
- Modifiers and abilities are removed from the first unit
- Modifiers and abilities are applied to the new unit
- The upgrade is always considered attached while in play (never unattached)

**Eligibility**: The new unit must be eligible for the upgrade based on its attachment restriction.

---

### Unattached Upgrades

An upgrade is **never** unattached while in play. If an upgrade would become unattached:
- It is immediately defeated
- This is checked during game state maintenance

**Example**: If an ability says "detach this upgrade" with no new target specified, the upgrade is defeated.

---

### Override Abilities

Some unit abilities **override** an upgrade's attachment restriction:

**Example**: "You may play or deploy one additional Pilot on this unit."

This ability allows attaching a Pilot upgrade even if another Pilot is already attached (normally restricted).

---

## Token Upgrades

### Experience Token
- **Type**: Token Upgrade
- **Trait**: LEARNED
- **Modifiers**: +1/+1
- **Creation**: "Give an Experience token to a unit"
- **Defeat**: Set aside (not discarded)

### Shield Token
- **Type**: Token Upgrade
- **Trait**: ARMOR
- **Modifiers**: +0/+0
- **Ability**: Prevents one instance of damage, then defeats itself
- **Creation**: "Give a Shield token to a unit"
- **Defeat**: Set aside (not discarded)

See `swu-card-types.md` for complete token rules.

---

## Upgraded Status

### Definition
A unit is considered **"upgraded"** if it has at least one upgrade attached to it.

### Abilities That Care About Upgraded Status
Some abilities check if a unit is upgraded:
- "If this unit is upgraded, it gets +2/+0"
- "Defeat an upgraded unit"

**Key Point**: Any upgrade (including token upgrades) makes a unit "upgraded."

---

## Multiple Copies of Gained Abilities

If a unit has multiple upgrades that give the same ability:

### Non-Numbered Keywords
(e.g., Sentinel, Ambush)
- **Do not stack**
- Having Sentinel from 2 upgrades = having Sentinel once

### Numbered Keywords
(e.g., Raid 1, Restore 2)
- **Stack additively**
- Raid 1 from Upgrade A + Raid 1 from Upgrade B = Raid 2

### Non-Keyword Abilities
- **Each instance applies separately**
- May trigger or apply multiple times

**Example**: A unit has two upgrades, each giving "When this unit attacks: Draw a card." When it attacks, both abilities trigger, so you draw 2 cards.

---

## Attachment Restriction Examples

### "Attach to a unit"
- Can attach to any unit (friendly or enemy, ground or space, leader or non-leader)

### "Attach to a friendly unit"
- Can only attach to units you control

### "Attach to a VEHICLE unit"
- Can only attach to units with the VEHICLE trait

### "Attach to a non-leader unit"
- Can attach to regular units but not Leader Units

### "Attach to a space unit"
- Can only attach to units in the space arena

### "Attach to [specific unit name]"
- Can only attach to a unit with that exact name

**Example**: An upgrade with "Attach to The Ghost" can only be played on a unit named "The Ghost."

---

## Common Upgrade Mistakes

### Mistake 1: Eligibility Checked Continuously
**Incorrect**: If a unit becomes ineligible for an upgrade, the upgrade is defeated
**Correct**: Eligibility is only checked when attaching; the upgrade stays attached even if the unit becomes ineligible

### Mistake 2: HP Modifier Not Affecting Remaining HP
**Incorrect**: A +0/+2 upgrade increases maximum HP but not remaining HP
**Correct**: HP modifiers increase both maximum HP and remaining HP by the same amount

### Mistake 3: Upgrade Owner Resolving Granted Abilities
**Incorrect**: The upgrade's controller resolves abilities granted to the attached unit
**Correct**: The unit's controller resolves abilities granted to it by upgrades

### Mistake 4: Upgrades Staying After Unit Leaves Play
**Incorrect**: When a unit is returned to hand, its upgrades stay in play
**Correct**: When a unit leaves play, all attached upgrades are defeated

### Mistake 5: Multiple Sentinels Stacking
**Incorrect**: A unit with 2 upgrades granting Sentinel has "double Sentinel"
**Correct**: Non-numbered keywords don't stack; Sentinel twice = Sentinel once

### Mistake 6: Negative HP Not Defeating Unit
**Incorrect**: A unit with negative remaining HP (due to upgrade removal) stays in play at 0 HP
**Correct**: A unit with 0 or negative remaining HP is immediately defeated

---

## Upgrade Timing

### When Modifiers Apply
Modifiers from upgrades apply **immediately** when the upgrade attaches:
- Power/HP changes take effect instantly
- Check for defeat if HP drops to 0 or below

### When Abilities Become Active
Abilities on upgrades (including granted abilities) become active **immediately** when the upgrade attaches.

### When Modifiers Are Removed
Modifiers are removed **immediately** when the upgrade detaches or is defeated:
- Power/HP changes take effect instantly
- Check for defeat if HP drops to 0 or below

---

## Cross-References

- **Card Types**: See `swu-card-types.md` for complete upgrade card type rules
- **Actions**: See `swu-actions-detailed.md` for playing upgrades
- **Abilities**: See `swu-abilities-system.md` for upgrade abilities
- **Effects**: See `swu-effects-and-modifiers.md` for how modifiers work
- **Damage**: See `swu-damage-and-defeat.md` for HP modifiers and defeat
- **Keywords**: See `swu-keywords-complete.md` for Piloting and Shielded
