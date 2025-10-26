# Star Wars Unlimited - Keywords (Complete Reference)

## Overview
This document provides complete rules for all keyword abilities in Star Wars Unlimited. Keywords are shorthand for common abilities that appear on many cards.

---

## Keyword Categories

Keywords fall into three categories based on how they function:

1. **Action Keywords** - Provide alternative ways to play cards
2. **Constant Keywords** - Always-active abilities
3. **Triggered Keywords** - Abilities that trigger automatically

---

## Action Keywords

These keywords provide alternative ways to play or use cards.

---

### Ambush

**Format**: Ambush

**Type**: Action Keyword (provides alternative play method)

**Rules**:
When you play a card with Ambush, you may play it as a **free action** instead of using your normal "Play a Card" action.

**How It Works**:
1. After your opponent takes an action (any action)
2. Before you become the active player
3. You may play one card with Ambush from your hand
4. Pay its cost normally (including aspect penalty)
5. The card enters play and resolves
6. Then you become the active player and take your normal action

**Key Points**:
- Ambush can be used after any opponent action, including passing
- You still pay the card's full cost (including aspect penalty)
- You may play only one Ambush card per opponent action
- After playing an Ambush card, you still take your normal action
- Playing a card with Ambush does not count as your action

**Example**:
Your opponent attacks with a unit. Before you take your action, you play a unit with Ambush from your hand. Then you take your normal action (you could attack, play another card, etc.).

---

### Coordinate

**Format**: Coordinate

**Type**: Action Keyword (provides alternative play method for units)

**Rules**:
When you play a unit with Coordinate, you may **exhaust one of your ready units** that shares a trait with it to **decrease its cost by an amount equal to that unit's power**.

**How It Works**:
1. Announce you are playing the unit with Coordinate
2. Optionally, choose a ready unit you control that shares a trait with the card being played
3. Exhaust that unit
4. Reduce the Coordinate unit's cost by the exhausted unit's current power
5. Pay the remaining cost (including aspect penalty on the full original cost)
6. The unit enters play

**Key Points**:
- Coordinate is optional - you may play the unit without using Coordinate
- The exhausted unit must share at least one trait with the card being played
- Cost reduction cannot make the cost negative (minimum 0)
- Aspect penalty is calculated on the **original cost**, not the reduced cost
- You still pay the aspect penalty normally

**Example**:
You play a 5-cost REBEL unit with Coordinate. You exhaust a ready REBEL unit with 3 power. The Coordinate unit now costs 2 to play (5 - 3 = 2). If there's an aspect penalty, calculate it based on the original cost of 5.

---

### Piloting

**Format**: Piloting

**Type**: Action Keyword (provides alternative play method for units)

**Rules**:
When you play a card with Piloting, you may **play it as an upgrade** attached to a friendly VEHICLE unit instead of playing it as a unit.

**How It Works**:
1. Announce you are playing the card with Piloting
2. Choose to play it either:
   - As a unit (normal play), OR
   - As an upgrade attached to a friendly VEHICLE unit
3. If playing as an upgrade:
   - Pay its cost normally
   - Attach it to a friendly VEHICLE unit
   - It is now an upgrade, not a unit
   - It grants its power and HP as modifiers to the attached unit
   - It is considered to have the attachment restriction: "Attach to a friendly VEHICLE unit"

**Key Points**:
- Piloting is optional - you may play the card as a unit normally
- When played as an upgrade, the card is an upgrade, not a unit
- The attached VEHICLE gains power/HP equal to the Pilot's printed power/HP (as modifiers: +X/+Y)
- "When Played" abilities on the Pilot trigger even when played as an upgrade
- A VEHICLE can have multiple Pilots (no inherent limit)
- Some VEHICLES have abilities that override the standard Piloting attachment restriction

**Example**:
You play Luke Skywalker (3 power, 3 HP, Piloting) as an upgrade on your X-Wing. Luke becomes an upgrade, and the X-Wing gets +3/+3.

---

### Saboteur

**Format**: Saboteur

**Type**: Action Keyword (provides alternative play method)

**Rules**:
When you play a card with Saboteur, you may **defeat one of your ready resources** to **decrease its cost by 1**.

**How It Works**:
1. Announce you are playing the card with Saboteur
2. Optionally, choose one of your ready resources
3. Defeat that resource (it goes to your discard pile)
4. Reduce the card's cost by 1
5. Pay the remaining cost (including aspect penalty)

**Key Points**:
- Saboteur is optional - you may play the card without using Saboteur
- The resource must be ready (not exhausted)
- You may use Saboteur multiple times on the same card if it has Saboteur multiple times
- Defeating the resource is part of paying the cost
- Aspect penalty is calculated on the original cost, not the reduced cost

**Example**:
You play a 4-cost event with Saboteur. You defeat one of your ready resources. The event now costs 3 to play.

---

## Constant Keywords

These keywords are always active while the card is in play.

---

### Grit

**Format**: Grit

**Type**: Constant Keyword (modifies attack rules)

**Rules**:
A unit with Grit can **attack enemy units while exhausted**.

**Key Points**:
- Grit only allows attacking units while exhausted
- Grit does NOT allow attacking bases while exhausted
- When a unit with Grit attacks while exhausted, it does not exhaust again (it's already exhausted)
- A unit with Grit still exhausts normally when attacking while ready

**Example**:
Your exhausted unit has Grit. On your turn, you may attack an enemy unit with it. You cannot attack the enemy base.

---

### Overwhelm

**Format**: Overwhelm

**Type**: Constant Keyword (modifies combat damage)

**Rules**:
When a unit with Overwhelm attacks another unit, if its power exceeds the defender's remaining HP, it deals the **excess damage to the enemy base**.

**How It Works**:
1. Unit with Overwhelm attacks an enemy unit
2. Combat damage is dealt simultaneously
3. Calculate: Attacker's power minus defender's remaining HP
4. If the result is positive, deal that much damage to the enemy base
5. This occurs after combat damage but before "On Attack" abilities

**Key Points**:
- Overwhelm only applies when attacking units, not when attacking bases
- Overwhelm damage is dealt to the base even if the attacker is defeated in combat
- Overwhelm triggers after combat damage is dealt
- If the defender has more HP than the attacker's power, no Overwhelm damage occurs

**Example**:
Your 5-power unit with Overwhelm attacks an enemy unit with 2 remaining HP. Combat damage is dealt: the defender takes 5 damage (defeated), your unit takes the defender's power. Then, Overwhelm triggers: 5 - 2 = 3 excess damage. Deal 3 damage to the enemy base.

---

### Restore [X]

**Format**: Restore X (where X is a number)

**Type**: Constant Keyword (provides healing ability)

**Rules**:
A unit with Restore X has the action ability: **"Action: Heal X damage from a base."**

**How It Works**:
1. On your turn, as your action, use the Restore ability
2. Choose a base (yours or your opponent's)
3. Heal X damage from that base
4. A base cannot be healed beyond its maximum HP

**Key Points**:
- Restore is an action ability, so using it takes your entire action for the turn
- You must exhaust the unit if the ability shows an exhaust cost (check the specific card)
- Restore can target any base (friendly or enemy)
- Multiple instances of Restore on the same unit do not combine; each is a separate action ability

**Example**:
Your unit has Restore 3. On your turn, you use its action ability to heal 3 damage from your base.

---

### Sentinel

**Format**: Sentinel

**Type**: Constant Keyword (modifies attack targeting)

**Rules**:
Units in the same arena as a unit with Sentinel cannot attack the enemy base or non-Sentinel enemy units while the Sentinel unit is in play.

**How It Works**:
1. When a unit declares an attack against a base
2. Check if the enemy controls any Sentinel units in the same arena as the attacker
3. If yes, the attacker must change its target to one of those Sentinel units

**Key Points**:
- Sentinel only affects attacks in the same arena (ground Sentinel blocks ground attacks, space Sentinel blocks space attacks)
- If multiple Sentinel units are in the same arena, the attacker chooses which to attack
- Sentinel units must be defeated before non-Sentinel units or the base can be attacked
- Sentinel **overrides** "can't be attacked" abilities (special exception to the restrictions-override-permissions rule)
- Sentinel does not prevent abilities from targeting or affecting the base

**Example**:
Your opponent controls a Sentinel unit in the ground arena. When you attack with a ground unit, you must attack that Sentinel unit. You cannot attack the base or other ground units until the Sentinel is defeated.

---

### Shielded [X]

**Format**: Shielded X (where X is a number)

**Type**: Constant Keyword (enters play with Shield tokens)

**Rules**:
When a unit with Shielded X enters play, it gains X Shield tokens.

**How It Works**:
1. The unit enters play
2. Immediately attach X Shield tokens to it
3. Each Shield token prevents one instance of damage

**Key Points**:
- Shield tokens are token upgrades that prevent damage
- Shielded only triggers when the unit enters play, not at other times
- If a unit leaves play and returns, Shielded triggers again

**Shield Token Rules**:
- When damage would be dealt to the attached unit, prevent that damage and defeat one Shield token
- Only one Shield token is defeated per instance of damage, regardless of the amount

**Example**:
You play a unit with Shielded 2. It enters play and immediately gains 2 Shield tokens. The first 2 instances of damage dealt to it will be prevented (one Shield token defeated per instance).

---

## Triggered Keywords

These keywords trigger automatically when their condition is met.

---

### Bounty [X]

**Format**: Bounty X (where X is a number)

**Type**: Triggered Keyword

**Trigger Condition**: When Defeated

**Rules**:
**"When Defeated: The player who defeated this gains X resources."**

**How It Works**:
1. A unit with Bounty is defeated
2. Determine which player is responsible for defeating it
3. That player places the top X cards of their deck into their resource zone, exhausted
4. If the player's deck has fewer than X cards, place all remaining cards as resources

**Key Points**:
- Bounty is a triggered ability that goes into the ability queue when the unit is defeated
- The player responsible for the defeat (not the owner of the Bounty unit) gains the resources
- Resources from Bounty enter play exhausted
- See `swu-fundamentals.md` for rules on determining responsibility for defeat

**Example**:
You defeat an enemy unit with Bounty 2. When it is defeated, you place the top 2 cards of your deck into your resource zone, exhausted.

---

### Raid [X]

**Format**: Raid X (where X is a number)

**Type**: Triggered Keyword

**Trigger Condition**: On Attack

**Rules**:
**"On Attack: If you played another card this phase, deal X damage to the defending base."**

**How It Works**:
1. A unit with Raid attacks
2. Before combat damage, check: Did you play any card during this Action phase?
3. If yes, deal X damage to the enemy base
4. Then combat damage resolves normally

**Key Points**:
- Raid triggers "On Attack," which is after the defender is declared but before combat damage
- "Played another card" means any card: unit, event, upgrade, or even the Raid unit itself (if it was played this phase)
- Raid damage is dealt to the base regardless of what is being attacked
- Multiple instances of Raid stack (Raid 1 + Raid 1 = Raid 2)
- Raid damage is dealt even if the attacker is defeated before combat damage

**Example**:
You play a unit with Raid 2, then attack with it. Before combat damage, Raid triggers: you played the unit this phase, so deal 2 damage to the enemy base. Then resolve combat damage normally.

---

### Smuggle

**Format**: Smuggle

**Type**: Triggered Keyword

**Trigger Condition**: When in resources

**Rules**:
A card with Smuggle has: **"As a resource, play this card for free."** This is an action ability that can be used while the card is a resource.

**How It Works**:
1. You have a facedown resource with Smuggle
2. On your turn, as an action, you may reveal that resource
3. Play the card for free (no cost, no aspect penalty)
4. The card enters play or resolves normally

**Key Points**:
- Smuggle allows playing the card from the resource zone as a free action (Action ability)
- You do not pay the card's cost or aspect penalty when using Smuggle
- Using Smuggle is an action (one of your five action options)
- The resource must be facedown (unrevealed) to use Smuggle
- "When Played" abilities trigger normally when played via Smuggle

**Example**:
You have a unit with Smuggle as a facedown resource. On your turn, you use the Smuggle ability (as your action). Reveal the resource and play the unit for free.

---

## Special Keyword Interactions

### Multiple Instances of the Same Keyword

#### Keywords Without Numbers
If a unit has multiple instances of the same keyword without numbers (e.g., Sentinel, Grit):
- **The keyword does not stack**
- Having Sentinel twice is the same as having Sentinel once

#### Keywords With Numbers
If a unit has multiple instances of a numbered keyword (e.g., Raid, Bounty, Restore, Shielded):
- **The keyword stacks additively**
- Raid 1 + Raid 1 = Raid 2
- Bounty 1 + Bounty 2 = Bounty 3

**Example**: A unit with "Raid 1" gains another ability granting "Raid 2." It now has Raid 3.

---

### Keywords on Token Units

When a token unit is created, if it gains a keyword:
- Action keywords function normally
- Constant keywords function normally
- Triggered keywords that say "When Played" are treated as **"When Created"** instead

**Example**: If a Battle Droid token is created with "When Played: Draw a card," the ability triggers when the token is created.

---

### Keywords and "Gains"

If an ability says "attached unit gains [keyword]," the attached unit is considered to have that keyword:
- It can use the keyword normally
- The keyword can be lost if the ability is removed
- The keyword counts for abilities that count keywords

**Example**: An upgrade says "Attached unit gains Ambush." The attached unit can now be played with Ambush.

---

## Keyword Priority and Timing

### Keywords That Affect Playing Cards
- **Ambush**, **Coordinate**, **Piloting**, **Saboteur**, **Smuggle**
- These resolve during the "Play a Card" action or as special actions
- Timing: As the card is being played (during cost payment or play method)

### Keywords That Affect Combat
- **Grit**, **Overwhelm**, **Raid**, **Sentinel**
- These resolve during the attack sequence
- Timing: See `swu-combat-system.md` for detailed attack sequence

### Keywords That Trigger on Entry/Exit
- **Shielded**, **Bounty**
- These trigger when the unit enters play (Shielded) or is defeated (Bounty)
- Timing: After the triggering event, during ability queue resolution

---

## Keyword Reminder Text

Some cards include reminder text in parentheses that explains what a keyword does. Reminder text is not part of the ability and has no rules effect—it's just a helpful reminder.

**Example**: "Ambush (Play this card for free after an opponent takes an action.)"

---

## Keywords and Restrictions

### "Can't" Effects
If an effect says a unit "can't" do something, it overrides keyword abilities:
- "This unit can't attack" prevents attacking even with Grit
- **Exception**: Sentinel overrides "can't be attacked" (special rule)

### "Loses All Abilities"
If a unit loses all abilities, it loses all keywords as well.

---

## Common Keyword Mistakes

### Mistake 1: Grit Attacking Bases
**Incorrect**: Exhausted unit with Grit can attack bases
**Correct**: Grit only allows attacking units while exhausted, not bases

### Mistake 2: Overwhelm When Attacking Bases
**Incorrect**: Overwhelm deals extra damage when attacking bases
**Correct**: Overwhelm only triggers when attacking units, never bases

### Mistake 3: Raid Checking Wrong Timing
**Incorrect**: Raid checks if you played another card this round
**Correct**: Raid checks if you played another card this **phase** (Action phase only)

### Mistake 4: Coordinate and Aspect Penalty
**Incorrect**: Calculate aspect penalty on the reduced cost
**Correct**: Calculate aspect penalty on the original cost, then apply Coordinate reduction

### Mistake 5: Sentinel Only in One Arena
**Incorrect**: Ground Sentinel prevents all attacks on the base
**Correct**: Ground Sentinel only prevents ground attacks; space units can still attack the base

### Mistake 6: Multiple Sentinels Blocking All Attacks
**Incorrect**: If there are 3 Sentinel units, you must attack all 3 before attacking anything else
**Correct**: You must attack a Sentinel (choose one), but you can attack the same Sentinel multiple times

---

## Cross-References

- **Abilities**: See `swu-abilities-system.md` for how keywords fit into the ability system
- **Actions**: See `swu-actions-detailed.md` for playing cards with action keywords
- **Combat**: See `swu-combat-system.md` for Overwhelm, Raid, Grit, and Sentinel in detail
- **Tokens**: See `swu-card-types.md` for Shield token and other token rules
- **Resources**: See `swu-deck-resources-aspects.md` for Smuggle and resource rules
