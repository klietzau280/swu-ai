# Star Wars Unlimited - Combat System

## Overview
This document provides comprehensive rules for the attack sequence, combat damage, and all combat-related mechanics in Star Wars Unlimited.

---

## Combat Basics

### Attacking as an Action
Attacking with a unit is one of the five actions available during the Action phase. To attack:
- You must be the active player (it's your turn)
- You must control a ready unit
- The unit must not be restricted from attacking

### Arenas and Targeting
- **Ground units** can attack: enemy ground units, enemy base
- **Space units** can attack: enemy space units, enemy base
- Ground units **cannot** attack space units or targets in space
- Space units **cannot** attack ground units or targets on the ground

---

## Complete Attack Sequence

### Step 1: Declare Attacker
- Choose one of your ready units
- Announce that unit is attacking
- **Immediately exhaust the unit**

**Key Point**: Once exhausted, the attack is committed. You cannot cancel or take back this decision.

**Exception**: Units with Grit can attack units (not bases) while exhausted.

---

### Step 2: Declare Target
Choose one legal target for the attack:

#### Legal Targets (Ground Attacker)
- Any enemy ground unit
- Enemy base

#### Legal Targets (Space Attacker)
- Any enemy space unit
- Enemy base

**Restrictions**:
- Cannot attack your own units or base
- Cannot attack targets in the other arena
- Must respect Sentinel rules (see Step 3)

---

### Step 3: Check for Sentinel

If you declared an attack against the **enemy base**, check for Sentinel:

1. Does your opponent control any units with **Sentinel** in the same arena as your attacker?
2. **If YES**: You **must** redirect your attack to one of those Sentinel units
3. **If NO**: The attack proceeds against the base

**Sentinel Rules**:
- Only Sentinel units in the **same arena** apply (ground Sentinel for ground attacks, space Sentinel for space attacks)
- If multiple Sentinel units exist, the attacker chooses which one to attack
- Sentinel units must be defeated before you can attack the base or non-Sentinel units
- Sentinel **overrides** "can't be attacked" abilities (special exception)

**Example**: You declare an attack with your ground unit against the enemy base. Your opponent controls a ground unit with Sentinel. You must change your target to that Sentinel unit.

---

### Step 4: Resolve "When This Unit Attacks" Abilities

**Trigger Condition**: When [this specific unit] attacks

Any abilities that trigger when your specific attacking unit attacks go into the ability queue now.

**Examples**:
- "When this unit attacks: Ready this unit"
- "When this unit attacks: Deal 1 damage to the defending unit"

**Key Points**:
- Only abilities on the attacking unit that reference itself trigger here
- These abilities are queued but not yet resolved

---

### Step 5: Resolve "When a Unit Attacks" Abilities

**Trigger Condition**: When a unit attacks (generic)

Any abilities that trigger when any unit attacks go into the ability queue now.

**Examples**:
- "When a friendly unit attacks: Draw a card"
- "When an enemy unit attacks: Deal 1 damage to it"

**Key Points**:
- Abilities on other cards that care about any unit attacking trigger here
- These join the ability queue with abilities from Step 4

---

### Step 6: Resolve All "When Attacking" Abilities

Process the ability queue:
1. Resolve abilities according to priority rules (see `swu-timing-and-priority.md`)
2. If any abilities trigger during this resolution, add them to the queue
3. Continue until the queue is empty

**Important**: The attack target has not yet been "attacked" at this point—these are "When Attacking" abilities, not "When Attacked" abilities.

---

### Step 7: Defender Declared

The target of the attack is now officially the "defender" for purposes of abilities and effects.

**Key Terms**:
- **Attacker**: The unit you exhausted to attack
- **Defender**: The unit or base being attacked
- **Defending unit**: If the defender is a unit
- **Defending base**: If the defender is a base

---

### Step 8: Resolve "When This Unit is Attacked" Abilities

**Trigger Condition**: When [this specific unit] is attacked

If the defender is a unit, any abilities on that unit that trigger when it is attacked go into the ability queue now.

**Examples**:
- "When this unit is attacked: Deal 2 damage to the attacker"
- "When this unit is attacked: Ready this unit"

**Key Points**:
- Only abilities on the defending unit that reference itself trigger here
- The base cannot have "When Attacked" abilities (only units)

---

### Step 9: Resolve "When Attacked" Abilities (Generic)

**Trigger Condition**: When a unit is attacked (generic)

Any abilities that trigger when any unit is attacked go into the ability queue now.

**Examples**:
- "When a friendly unit is attacked: Give it a Shield token"
- "When an enemy unit is attacked: Exhaust that unit"

---

### Step 10: Resolve All "When Attacked" Abilities

Process the ability queue:
1. Resolve abilities according to priority rules
2. If any abilities trigger during this resolution, add them to the queue
3. Continue until the queue is empty

---

### Step 11: Deal Combat Damage

**If the defender is a unit**:
- The attacker deals damage to the defender equal to the attacker's **current power**
- The defender deals damage to the attacker equal to the defender's **current power**
- This damage is dealt **simultaneously**

**If the defender is a base**:
- The attacker deals damage to the base equal to the attacker's **current power**
- The base does **not** deal damage back to the attacker
- The attacker remains in its arena (does not move to the base zone or anywhere else)

**Key Points**:
- Use the unit's **current** power at the time damage is dealt (after modifiers from abilities)
- Combat damage can be prevented, reduced, or redirected by abilities
- Units with 0 or negative power deal no damage
- Combat damage is dealt even if the attacker or defender has been modified during previous steps

---

### Step 12: Apply Overwhelm (If Applicable)

**Overwhelm Check**: If the attacker has the Overwhelm keyword and attacked a **unit** (not a base):

1. Calculate: Attacker's power minus defender's remaining HP (before combat damage)
2. If the result is **positive** (attacker's power exceeds defender's remaining HP):
   - Deal that excess damage to the **enemy base**
3. If the result is **zero or negative**:
   - No Overwhelm damage

**Examples**:

**Example 1**: Your 6-power unit with Overwhelm attacks an enemy unit with 4 remaining HP.
- Combat damage: Defender takes 6, attacker takes defender's power
- Overwhelm: 6 - 4 = 2 excess damage
- Deal 2 damage to enemy base

**Example 2**: Your 3-power unit with Overwhelm attacks an enemy unit with 5 remaining HP.
- Combat damage: Defender takes 3, attacker takes defender's power
- Overwhelm: 3 - 5 = -2 (negative)
- No Overwhelm damage

**Key Points**:
- Overwhelm only triggers when attacking **units**, never when attacking bases
- Overwhelm damage is dealt to the enemy base after combat damage
- Overwhelm damage is dealt even if the attacker is defeated during combat
- Calculate based on the defender's remaining HP **before** combat damage (not after)

---

### Step 13: Resolve "On Attack" Abilities

**Trigger Condition**: On Attack

Any abilities that trigger "On Attack" go into the ability queue now.

**Examples**:
- **Raid X**: "On Attack: If you played another card this phase, deal X damage to the defending base"
- Custom "On Attack" abilities

**Key Points**:
- "On Attack" triggers **after** combat damage and Overwhelm
- This is distinct from "When Attacking" (which triggers before the defender is declared)
- Raid triggers here, after combat damage

---

### Step 14: Resolve All "On Attack" Abilities

Process the ability queue:
1. Resolve abilities according to priority rules
2. If any abilities trigger during this resolution, add them to the queue
3. Continue until the queue is empty

---

### Step 15: Game State Check

Perform game state maintenance:
1. **Defeat units with 0 HP**: Any unit with 0 remaining HP is defeated
2. **Check base defeat**: If the enemy base has 0 remaining HP, that player loses
3. **Uniqueness check**: If duplicates of unique cards exist, resolve
4. **Unattached upgrade check**: Defeat unattached upgrades
5. **Captured unit check**: Free captured units if needed

---

### Step 16: Attack Complete

The attack is now complete. Your action ends. The other player becomes the active player.

---

## Combat Timing Diagram

```
Declare Attacker (exhaust unit)
  ↓
Declare Target
  ↓
Check Sentinel (redirect if needed)
  ↓
"When [This Unit] Attacks" triggers queue
  ↓
"When a Unit Attacks" triggers queue
  ↓
Resolve all "When Attacking" abilities
  ↓
Defender officially declared
  ↓
"When [This Unit] is Attacked" triggers queue
  ↓
"When a Unit is Attacked" triggers queue
  ↓
Resolve all "When Attacked" abilities
  ↓
Deal Combat Damage (simultaneous)
  ↓
Apply Overwhelm (if applicable)
  ↓
"On Attack" abilities trigger and queue
  ↓
Resolve all "On Attack" abilities
  ↓
Game State Check
  ↓
Attack Complete
```

---

## Special Combat Scenarios

### Attacking While Exhausted (Grit)

**Grit Keyword**: A unit with Grit can attack **enemy units** while exhausted.

**Rules**:
- The unit may attack enemy units even while exhausted
- It does **not** exhaust again (it's already exhausted)
- It still **cannot** attack bases while exhausted
- When ready, it can attack normally (including bases)

**Example**: Your exhausted unit has Grit. You may attack an enemy unit with it. You cannot attack the enemy base.

---

### Multiple Attackers, Same Target

You may attack the same target multiple times per round with different attackers.

**Example**: You attack an enemy unit with Unit A. Later in the same Action phase, you attack the same enemy unit with Unit B. This is legal.

---

### Readying During Attack

Some abilities ready the attacking unit during the attack sequence:

**Scenario**: "When this unit attacks: Ready this unit."

**Resolution**:
1. Exhaust the unit to attack
2. "When Attacking" ability triggers: Ready this unit
3. The unit is now ready, but the attack continues normally
4. The unit can attack again later this phase (if it remains ready)

---

### Attacker or Defender Leaves Play

If the attacker or defender leaves play during the attack sequence:

**Before Combat Damage**:
- If the attacker leaves play, the attack ends immediately (no combat damage)
- If the defender leaves play, the attack ends immediately (no combat damage)

**After Combat Damage**:
- Even if a unit is defeated by combat damage, "On Attack" abilities still resolve

---

### Attacker or Defender Changes Stats

If abilities modify the attacker's or defender's power or HP during the attack sequence:

**Before Combat Damage**:
- Use the **current** power when dealing combat damage
- Modifiers from abilities apply

**Example**: Your 3-power unit attacks. During "When Attacking" resolution, an ability gives it +2/+0. It now deals 5 combat damage.

---

### Preventing Combat Damage

Some abilities prevent combat damage:

**Rules**:
- If damage is prevented, it is not dealt
- Overwhelm does not apply (since no damage was dealt)
- "On Attack" abilities still trigger

**Example**: Your 5-power unit with Overwhelm attacks an enemy 2 HP unit. The defender has a Shield token. Combat damage is prevented by the Shield token. Overwhelm does not trigger (damage was prevented, not dealt).

---

## Raid and Combat

**Raid X**: "On Attack: If you played another card this phase, deal X damage to the defending base."

### Raid Timing
Raid triggers "On Attack," which is **after combat damage**.

### Raid Sequence
1. Combat damage is dealt
2. Overwhelm applies (if applicable)
3. Raid triggers
4. Check: Did you play another card this Action phase?
5. If yes: Deal X damage to the defending base
6. If no: No Raid damage

### What Counts for Raid
"Played another card" means:
- Any unit, event, or upgrade played from hand this Action phase
- Includes the Raid unit itself (if played this phase)
- Does **not** include cards put into play without playing (e.g., tokens created)

### Raid Targets the Base
Raid damage is always dealt to the defending **base**, even if you attacked a unit.

**Example**: You play a unit with Raid 2, then attack an enemy unit with it. After combat damage, Raid triggers. You played the unit this phase, so deal 2 damage to the enemy base (not the unit you attacked).

---

## Overwhelm in Detail

### Overwhelm Calculation

**Formula**: Excess damage = Attacker's power - Defender's remaining HP (before combat damage)

**Step-by-Step**:
1. Check the attacker's current power
2. Check the defender's remaining HP before combat damage
3. Subtract: Power - Remaining HP
4. If positive, deal that amount to the enemy base
5. If zero or negative, no Overwhelm damage

### Overwhelm Examples

**Example 1**: 5-power Overwhelm attacker vs 2 HP defender
- Excess: 5 - 2 = 3
- Deal 3 damage to enemy base

**Example 2**: 4-power Overwhelm attacker vs 6 HP defender
- Excess: 4 - 6 = -2
- No Overwhelm damage

**Example 3**: 7-power Overwhelm attacker vs 7 HP defender
- Excess: 7 - 7 = 0
- No Overwhelm damage

### Overwhelm and Damage Prevention

If combat damage is prevented (e.g., by a Shield token):
- Overwhelm does **not** apply
- Overwhelm only triggers if damage is actually dealt

**Example**: Your 5-power Overwhelm unit attacks a 2 HP unit with a Shield token. Combat damage is prevented. No Overwhelm damage.

### Overwhelm and Power Modifiers

If the attacker's power is modified during the attack:
- Use the **current** power when calculating Overwhelm
- Modifiers from abilities apply

**Example**: Your 3-power Overwhelm unit attacks a 2 HP defender. An ability gives your unit +2/+0 during combat. It now has 5 power. Overwhelm: 5 - 2 = 3 damage to base.

---

## Combat Damage in Detail

### Simultaneous Damage
When a unit attacks another unit, both deal damage simultaneously:
- Both units take damage at the exact same time
- Neither unit's damage is dealt "first"

**Implication**: Even if the defender would be defeated, it still deals its damage to the attacker.

**Example**: Your 3/3 unit attacks a 3/1 enemy unit. Both deal 3 damage simultaneously. Your unit takes 3 damage (defeated). The enemy unit takes 3 damage (defeated). Both are defeated.

### Combat Damage is Not Simultaneous for Attacker vs Base
When attacking a base:
- The attacker deals damage to the base
- The base does not deal damage back
- This is **not** simultaneous (only one direction)

### Zero or Negative Power
If a unit has 0 or negative power:
- It deals **no combat damage**
- Overwhelm does not apply (no excess damage)

**Example**: Your unit has 0 power (due to a modifier). It attacks an enemy unit. No combat damage is dealt by your unit. The enemy unit deals its damage normally.

### Combat Damage Cannot Be Negative
Combat damage is always 0 or positive, never negative.

---

## Sentinel in Detail

### Sentinel Priority

**Rule**: While a Sentinel unit is in play, units in the same arena cannot attack the base or non-Sentinel units.

### Sentinel Targeting

1. You declare an attack against the base
2. Check: Does the enemy control Sentinel units in the same arena?
3. **If yes**: Redirect to one of those Sentinel units (attacker's choice)
4. **If no**: Attack proceeds against the base

### Multiple Sentinel Units

If the enemy controls multiple Sentinel units in the same arena:
- You must attack **one** of them (your choice which)
- You do not need to attack all of them
- You can attack the same Sentinel multiple times

**Example**: Enemy controls 2 ground Sentinel units. You attack with a ground unit. You must choose one of the Sentinel units to attack. You can attack the same one again later with another unit.

### Sentinel and "Can't Be Attacked"

**Special Rule**: Sentinel **overrides** "can't be attacked" abilities.

Even if a unit has "can't be attacked," Sentinel forces it to be attacked (if it has Sentinel).

**Example**: An enemy unit has both Sentinel and "This unit can't be attacked." You attack with a ground unit. Sentinel forces you to attack that unit, overriding the "can't be attacked" restriction.

### Sentinel in Different Arenas

Sentinel only applies to attacks in the same arena:
- Ground Sentinel only blocks ground attacks
- Space Sentinel only blocks space attacks

**Example**: Enemy controls a ground Sentinel unit. You attack with a space unit. Sentinel does not apply—you can attack the base or any space unit.

### Defeating Sentinel Units

Once all Sentinel units in an arena are defeated:
- Units in that arena can attack the base or non-Sentinel units normally

---

## Common Combat Mistakes

### Mistake 1: Base Dealing Damage
**Incorrect**: When a unit attacks a base, the base deals damage back
**Correct**: Bases never deal combat damage

### Mistake 2: Overwhelm on Base Attacks
**Incorrect**: Overwhelm applies when attacking bases
**Correct**: Overwhelm only applies when attacking units

### Mistake 3: Raid Timing
**Incorrect**: Raid triggers before combat damage
**Correct**: Raid triggers after combat damage (On Attack)

### Mistake 4: Grit Attacking Bases
**Incorrect**: Grit allows attacking bases while exhausted
**Correct**: Grit only allows attacking units while exhausted

### Mistake 5: Sequential Combat Damage
**Incorrect**: Attacker deals damage first, then defender deals damage
**Correct**: Combat damage is dealt simultaneously

### Mistake 6: Sentinel in Wrong Arena
**Incorrect**: Ground Sentinel prevents space attacks on the base
**Correct**: Sentinel only applies to the same arena

### Mistake 7: Overwhelm Calculation After Damage
**Incorrect**: Calculate Overwhelm based on remaining HP after combat damage
**Correct**: Calculate Overwhelm based on remaining HP before combat damage

---

## Cross-References

- **Actions**: See `swu-actions-detailed.md` for the "Attack With a Unit" action
- **Keywords**: See `swu-keywords-complete.md` for Grit, Overwhelm, Raid, Sentinel rules
- **Abilities**: See `swu-abilities-system.md` for triggered ability resolution
- **Timing**: See `swu-timing-and-priority.md` for ability queue and priority rules
- **Damage**: See `swu-damage-and-defeat.md` for damage and defeat mechanics
