# Star Wars Unlimited - Advanced Rules

## Overview
This document covers edge cases, complex interactions, special card mechanics, and advanced rules clarifications that don't fit neatly into other categories.

---

## The Force Token

### What is the Force Token?
The Force token is a special token with unique rules. It represents control over "The Force" in Star Wars Unlimited.

### Force Token Attributes
- **Name**: "The Force"
- **Type**: Token (Force Token subtype)
- **Zone**: Base zone
- **No traits**

### Creating Your Force Token

Some abilities instruct you to "create your Force token." When this happens:
1. Take a Force token from the set-aside tokens
2. Place it in your base zone
3. It enters play ready (unless specified otherwise)

### One Per Player Rule
**A player can only control one Force token at a time.**

If an ability instructs you to create your Force token when you already control one:
- Ignore that instruction
- No effect occurs

### Force Token Mechanics

#### Zone Restrictions
- The Force token must remain in your base zone
- It cannot leave your base zone for any reason
- If an ability would move it, ignore that instruction

#### Ready/Exhausted
- The Force token can be ready or exhausted
- It readies during the Regroup phase like other cards
- Some abilities exhaust or ready the Force token as a cost or effect

#### Abilities on The Force
The Force token itself has no printed abilities. However, other cards may grant it abilities or reference it.

### Common Force Token Interactions

**Example 1**: "Create your Force token, then ready it."
- If you don't have your Force token, create it (enters ready)
- If you already have it, ready it

**Example 2**: "If you control The Force, [effect]."
- Checks if you control your Force token
- The Force token must be in play (in your base zone)

---

## Uniqueness

### Unique Cards
Some cards have a unique icon (◆) before their name. These are "unique cards."

### Unique Card Rules

#### Deck Construction
- You may include up to 3 copies of a unique card in your deck (same as non-unique cards)

#### In Play
- **A player may only control one copy of each unique card** (by name and subtitle) at a time
- If a player would control multiple copies, they must choose one and defeat the others

### Uniqueness Check (Game State Maintenance)

**When Checked**: After any action or ability resolution

**Process**:
1. Check: Does a player control multiple copies of the same unique card?
2. If yes: That player **chooses** one copy to keep
3. Defeat all other copies
4. "When Defeated" abilities trigger for defeated copies

### What Counts as "The Same" Unique Card?
Two cards are considered the same unique card if they have:
- **The same name**
- **The same subtitle** (if any)

**Example**: "Luke Skywalker, Jedi Knight" and "Luke Skywalker, Faithful Friend" are different unique cards (different subtitles).

### Uniqueness and Opponent
Uniqueness is checked per player, not globally:
- You can control "Darth Vader, Dark Lord of the Sith"
- Your opponent can also control "Darth Vader, Dark Lord of the Sith"
- This is legal (different players)

### Responsibility for Defeat
When a unique card is defeated due to the uniqueness rule:
- The player who controls the duplicates is responsible for the defeat
- This matters for abilities like Bounty

---

## Capturing Cards

### What is Capturing?
Some abilities "capture" cards by attaching them facedown to a unit. Captured cards are out of play.

### How Capturing Works

**Format**: "Capture a card [specification]."

**Process**:
1. Choose a card that meets the specification
2. Turn that card facedown
3. Attach it to the capturing unit (typically the card with the capture ability)
4. The captured card is now out of play

### Captured Card Rules

#### Zone
Captured cards are **not in any zone**:
- Not in hand, deck, discard pile, or in play
- In a special "captured" state

#### Visibility
Captured cards are facedown but their identity is **open information**:
- Any player may look at captured cards
- Attributes are known

#### Leaving Play
When a captured card is turned facedown and captured, it **leaves play**:
- All damage is removed
- All modifiers are removed
- Attached upgrades are defeated

### Freeing Captured Cards

**When the capturing unit leaves play** (for any reason):
1. All cards captured by it are freed
2. Each freed card enters play **exhausted** in its designated zone **under its owner's control**
3. This happens immediately during game state maintenance

**Example**: A ground unit with 2 captured units is defeated. Both captured units enter the ground arena, exhausted, under their owners' control.

### Multiple Captured Cards
A unit can capture multiple cards. Each is attached facedown separately.

---

## Control-Changing Effects

### Taking Control
Some abilities allow you to "take control" of a card:

**Effect**: "Take control of target unit."

**Result**:
- You become the controller of that unit
- The unit moves to your side of the arena (if applicable)
- You can attack with it, use its abilities, etc.
- The original owner still owns it (ownership never changes)

### Control and Defeat
When a unit you control (but don't own) is defeated:
- It moves to its **owner's** discard pile (not yours)
- Ownership determines which discard pile

### Control and Leader Units
**Special Rule**: Leader Units cannot change control.

If an ability would cause a Leader Unit to change control:
- The Leader Unit is **defeated instead**
- It returns to its owner's base zone (Leader side, exhausted)

---

## Searching and Revealing

### Searching
Some abilities instruct you to search a zone (usually a deck):

**Format**: "Search your deck for [specification]."

**Process**:
1. Look through the specified zone
2. Find a card that meets the specification (if any)
3. Reveal it to your opponent (unless told otherwise)
4. Do whatever the ability says with it (put in hand, play it, etc.)
5. Shuffle the deck (if it was a deck)

### Hidden Information and Searching
When searching, you may choose **not** to find a card, even if valid options exist (unless the ability says "if able" or similar).

**Example**: "Search your deck for a unit and play it." You may choose not to find a unit (even if you have one) because searching involves hidden information.

### Revealing Cards
Some abilities require revealing cards:

**Format**: "Reveal a [specification] from your hand."

**Process**:
1. Show the card to your opponent
2. Verify it meets the specification
3. Continue with the ability's instructions

---

## Targeting

### Valid Targets
A target is valid if:
- It exists in the game state
- It meets the targeting requirements
- It is not protected from targeting ("can't be targeted")

### Choosing Targets
Targets are chosen:
- **For action abilities**: When the ability is announced
- **For triggered abilities**: When the ability begins resolving

### Invalid Targets on Resolution
If a target becomes invalid before an ability resolves:
- The ability still resolves
- Ignore the part that affects the invalid target
- Resolve the rest as much as possible

---

## "Can't" Effects and Restrictions

### Can't Overrides Can
If an effect says something "can't" happen, it overrides any effect that says it "can" happen.

**Example**:
- Card A: "This unit can attack bases."
- Card B: "Units can't attack bases."
- Result: The unit cannot attack bases (can't overrides can)

### Special Exceptions to "Can't"

#### Sentinel Overrides "Can't Be Attacked"
Even if a unit has "can't be attacked," Sentinel forces it to be attacked (if it has Sentinel and is in the appropriate arena).

#### Unpreventable Damage Overrides "Can't Be Damaged"
Even if a unit has "can't be damaged," unpreventable damage is still dealt to it.

---

## Delayed Effects Edge Cases

### Delayed Effects Persist
Once a delayed effect is created, it persists even if:
- The source card leaves play
- The controller changes
- The game state changes

**Example**: "Ready a unit. At the end of this phase, exhaust it." Even if the card that created this effect is defeated, the delayed effect still triggers at end of phase.

### Tracking Delayed Effects
Players are responsible for tracking delayed effects. It may be helpful to:
- Place a token or reminder on the affected card
- Write a note
- Verbally remind each other

---

## Copying and Moving Cards

### Copying Effects
Currently, Star Wars Unlimited does not have explicit "copy" mechanics. If introduced in future sets, they would create a new instance of an ability or card.

### Moving Cards Between Zones
When a card moves from one zone to another:
- It is considered to leave the first zone
- It is considered to enter the second zone
- Appropriate abilities trigger ("When this leaves play," "When this enters play," etc.)

---

## Multiple Instances of Same Ability

### Non-Keyword Abilities
If a card has multiple instances of the same non-keyword ability (not Ambush, Raid, etc.):
- Each instance applies separately
- Each may trigger separately

**Example**: A unit has two instances of "When this unit attacks: Draw a card." When it attacks, you draw 2 cards (both abilities trigger).

### Keyword Abilities
See `swu-keywords-complete.md` for how multiple instances of keyword abilities stack (or don't stack).

---

## Cost Modification Edge Cases

### Reducing Cost Below Zero
Cost cannot be reduced below 0.

**Example**: A 2-cost card with "costs 3 less to play" has a final cost of 0 (not -1).

### Aspect Penalty and Cost Reduction
**Important**: Aspect penalty is calculated based on the **original printed cost**, not the reduced cost.

**Example**: A 4-cost card with an aspect penalty of +1 is reduced by 2 (due to an ability). Total cost: (4-2) + 1 = 3.

Actually, this is incorrect based on previous rules. Let me correct:

**Correct Calculation**:
- Original cost: 4
- Aspect penalty: +1 (calculated on original cost)
- Cost reduction: -2
- Total: 4 + 1 - 2 = 3

---

## Empty Deck Rules

### Drawing from an Empty Deck
If you must draw a card and your deck is empty:
- You do not draw
- You take **1 damage to your base** for each card you cannot draw

**Example**: An ability says "Draw 3 cards." Your deck has 1 card. You draw that 1 card, then take 2 damage to your base.

### Deck Out Win Condition
If the damage from not drawing defeats your base:
- You immediately lose the game
- Your opponent immediately wins

---

## Replacement Effect Interactions

### Multiple Replacement Effects
If multiple replacement effects would apply to the same event:
- The controller of the affected object chooses the order
- Apply them one at a time
- Each may change how subsequent replacements apply

**Example**: Two Shield tokens on a unit. Damage would be dealt. First Shield prevents it and is defeated. The second Shield's replacement effect no longer applies (no damage is being dealt).

---

## Phases and Timing Windows

### No Actions During Regroup
Players cannot take actions during the Regroup phase:
- No playing cards
- No attacking
- No using action abilities

The only player choices are:
- Placing resources (optional)
- Resolving triggered abilities (choosing targets, making choices)

### End of Phase/Round Triggers
Some abilities trigger "at the end of [phase/round]":
- These trigger after all other activities in that phase
- They resolve in priority order (active player first)

---

## Numerical Edge Cases

### Fractions and Rounding
Currently, Star Wars Unlimited does not use fractions. All values are whole numbers. If future abilities divide or create fractions:
- Round down (unless specified otherwise)

### Negative Values
- **Power**: Can be 0 or negative (deals no damage)
- **HP**: Can be 0 or negative (unit is defeated)
- **Cost**: Cannot be negative (minimum 0)

---

## Leader-Specific Edge Cases

### Leader Providing Aspects
While your leader is deployed (as a Leader Unit):
- Only the **Leader Unit side** provides aspects (faceup side)
- The Leader side (facedown) does not provide aspects

When the Leader Unit is defeated and flips back:
- The **Leader side** provides aspects again

### Epic Action After Defeat
If a leader uses its Epic Action to deploy, then is defeated:
- The Epic Action counter remains on the ability
- Even if the leader returns to base zone, the Epic Action cannot be used again

---

## Token Availability

### Unlimited Token Supply
There is **no limit** on the number of tokens available:
- Experience tokens
- Shield tokens
- Unit tokens (Battle Droid, Clone Trooper, TIE Fighter, X-Wing)
- Force tokens

If you run out of physical tokens, use substitutes (dice, coins, etc.).

---

## Ability Text Interpretation

### "A" vs "An" vs "The"
- **"A unit"**: Any one unit
- **"The unit"**: A specific unit (usually mentioned earlier in the ability)
- **"An opponent"**: Any one opponent (or the opponent, if only two players)

### "Each" vs "All"
- **"Each"**: Process individually (one at a time)
- **"All"**: Process as a group (simultaneously)

**Example**: "Defeat each unit" vs "Defeat all units" – functionally similar, but "each" emphasizes individual processing.

### "Up To"
- **"Up to X"**: You may choose any number from 0 to X

**Example**: "Draw up to 3 cards" – you may draw 0, 1, 2, or 3 cards.

---

## Cross-References

- **Fundamentals**: See `swu-fundamentals.md` for golden rules and basic concepts
- **Card Types**: See `swu-card-types.md` for special card type rules
- **Timing**: See `swu-timing-and-priority.md` for ability queue and priority
- **Keywords**: See `swu-keywords-complete.md` for keyword-specific rules
- **Abilities**: See `swu-abilities-system.md` for ability types and resolution
