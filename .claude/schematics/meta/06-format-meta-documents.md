# Schematic 04: Format Meta Documents

## Objective
Transform analysis data into markdown documentation files: individual tournament decks and aggregate meta analysis documents.

---

## Prerequisites
- Completed **03-analyze-tournament-data.md**
- Analysis JSON exists: `data/raw/tournaments/meta_analysis.json`
- Validated decks exist: `data/raw/tournaments/validated_decks.json`
- Python 3 with standard library

---

## Output Goals

1. **Individual Deck Files** - One markdown per unique leader/base pairing
2. **Updated Competitive Archetypes** - Refresh `context/meta/swu-competitive-archetypes.md`
3. **Updated Leader/Base Guide** - Refresh `context/meta/swu-leader-base-guide.md`
4. **Updated AI Context** - Update timestamp in `context/meta/AI-DECKBUILDING-CONTEXT.md`

---

## Step-by-Step Instructions

### 1. Generate Individual Deck Files

For each unique leader/base pairing in the top archetypes, create a markdown file.

**Filename convention:**
```python
def slugify(text):
    """Convert text to URL-friendly slug."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)  # Remove punctuation
    text = re.sub(r'[-\s]+', '_', text)   # Replace spaces/hyphens with underscore
    return text

# Example:
# "Han Solo, Worth the Risk" / "Jedha City"
# → "han_solo_worth_the_risk_jedha_city.md"
```

**File location:**
```
context/meta/decks/[slugified_leader_name]_[slugified_base_name].md
```

**Markdown template for individual deck:**

```markdown
# [Leader Name] / [Base Name]

**Archetype**: [Classification - Aggro/Midrange/Control/Ramp]
**Prevalence**: [X decks (Y.Y%)]
**Data Source**: Tournament data from melee.gg (October 2025)

---

## Overview

[Auto-generated description based on archetype classification and key cards]

**Strategic Classification**: [Aggro/Midrange/Control/Ramp]
**Key Aspects**: [Leader aspects]

---

## Core Decklist

Based on [N] tournament decks with this pairing.

### Leader & Base
- **Leader**: [Leader Name with subtitle]
- **Base**: [Base Name, Location]

### Units ([X] cards)
[Table format sorted by cost]
| Cost | Card Name | Avg Copies | Inclusion % |
|------|-----------|------------|-------------|
| 3 | Millennium Falcon \| Piece of Junk | 2.8 | 93% |
| 5 | Chewbacca \| Faithful First Mate | 2.3 | 87% |
...

### Events ([X] cards)
| Cost | Card Name | Avg Copies | Inclusion % |
|------|-----------|------------|-------------|
| 2 | Confiscate | 2.5 | 80% |
...

### Upgrades ([X] cards)
| Cost | Card Name | Avg Copies | Inclusion % |
|------|-----------|------------|-------------|
| 2 | Hotshot DL-44 Blaster | 2.0 | 67% |
...

---

## Strategy

**Gameplan**: [Auto-generated based on archetype]
- **Early Game**: [Describe turns 1-3]
- **Mid Game**: [Describe turns 4-6]
- **Late Game**: [Describe turns 7+]

**Win Condition**: [Identify primary win condition]

**Key Synergies**:
[List common card packages found in this archetype]
- [Card A] + [Card B] → [Synergy description]

---

## Mana Curve

Average mana curve across [N] decks:

```
0: ▁ (1 cards)
1: ▂ (3 cards)
2: ▅ (8 cards)
3: ███ (14 cards)
4: ██ (9 cards)
5: ▅ (7 cards)
6: ▃ (5 cards)
7+: ▂ (3 cards)
```

**Peak**: 3 cost
**Average Cost**: [X.X]

---

## Matchups

[Optional - if win rate data available]

**Favorable**:
- [Archetype] (reason)

**Challenging**:
- [Archetype] (reason)

---

## Sample Decklist

[Most representative deck from the analyzed sample]

**Leader**: [Name]
**Base**: [Name]

**Main Deck (50 cards)**:

[Full decklist with exact counts, organized by type and cost]

3x Millennium Falcon | Piece of Junk
3x Tech | Source of Insight
...

**Source**: [Tournament/Player if available]

---

## Variations

Common variations of this archetype:

1. **[Variation Name]** ([N] decks)
   - Key differences: [List]
   - Includes: [Notable cards]

---

## Last Updated
[Date from analysis]
```

**Generation logic:**

```python
def create_deck_markdown(leader, base, decks, analysis, card_db):
    """Generate markdown file for a leader/base pairing."""

    # Find all decks with this pairing
    archetype = f"{leader} / {base}"
    pairing_decks = [d for d in decks
                     if d['leader'] == leader and d['base'] == base]

    if not pairing_decks:
        return

    # Calculate card frequencies
    card_counts = Counter()
    card_appearances = Counter()

    for deck in pairing_decks:
        deck_cards = set()
        for card in deck['cards']:
            card_name = card['name']
            count = card['count']
            card_counts[card_name] += count
            deck_cards.add(card_name)

        for card_name in deck_cards:
            card_appearances[card_name] += 1

    # Calculate averages and inclusion rates
    total_decks = len(pairing_decks)
    card_stats = []

    for card_name in card_counts:
        avg_copies = card_counts[card_name] / total_decks
        inclusion_pct = card_appearances[card_name] / total_decks * 100

        card_stats.append({
            'name': card_name,
            'avg_copies': avg_copies,
            'inclusion': inclusion_pct,
            'type': get_card_type(card_name, card_db),
            'cost': get_card_cost(card_name, card_db)
        })

    # Sort by type then cost
    card_stats.sort(key=lambda x: (x['type'], x['cost']))

    # Generate markdown
    # ... (use template above)

    # Write to file
    filename = slugify(f"{leader}_{base}") + ".md"
    filepath = Path(f"context/meta/decks/{filename}")
    filepath.parent.mkdir(parents=True, exist_ok=True)
    filepath.write_text(markdown_content, encoding='utf-8')
```

### 2. Update Competitive Archetypes Document

Read existing `context/meta/swu-competitive-archetypes.md` and update data sections while preserving structure.

**Sections to update:**

#### A. Overview Header
```markdown
## Overview
This document catalogs proven competitive archetypes based on tournament performance.

**Data Source**: [N] tournament decklists from melee.gg ([Date])
```

#### B. Top Tier Archetypes Section
Replace archetype entries with fresh data from analysis:

```markdown
### 1. [Archetype Name]
**Prevalence**: [N decks (X.X%)]
**Difficulty**: [Medium - default or infer from complexity]

**Leader Options:**
- [Leader Name] ([Set Code] - [Aspects])

**Base Options:**
- [Base Name] ([Aspect])

**Core Package (8-12 cards):**
```
[List most common cards with >70% inclusion rate]
3x [Card Name]
3x [Card Name]
2-3x [Card Name]
```

**Strategy:**
- [Auto-generate based on archetype classification]

**Win Condition:**
- [Identify from card analysis]
```

**Update logic:**
```python
def update_competitive_archetypes(analysis, output_path):
    """Update the competitive archetypes markdown."""

    # Load existing file
    existing = Path(output_path).read_text(encoding='utf-8')

    # Parse to preserve non-data sections (keep intro, footer, etc.)
    # Replace "Top Tier Archetypes" section with fresh data

    top_archetypes = analysis['top_archetypes'][:10]

    archetype_section = "## Top Tier Archetypes\n\n"

    for idx, archetype_data in enumerate(top_archetypes, 1):
        leader, base = archetype_data['pairing'].split(' / ')
        count = archetype_data['count']
        prevalence = archetype_data['prevalence']

        # Get core cards for this archetype
        core_cards = get_core_cards_for_archetype(leader, base, analysis)

        archetype_section += f"### {idx}. {leader}\n"
        archetype_section += f"**Prevalence**: {count} decks ({prevalence:.1f}%)\n"
        archetype_section += f"**Difficulty**: Medium\n\n"
        # ... (add other sections)

    # Replace section in existing markdown
    # Write updated file
```

### 3. Update Leader/Base Guide

Update `context/meta/swu-leader-base-guide.md` with fresh pairing statistics.

**Sections to update:**

#### A. Top Competitive Pairings
```markdown
## Top Competitive Pairings

Based on [N] tournament decklists ([Date]):

| Rank | Leader | Base | Decks | Prevalence |
|------|--------|------|-------|------------|
| 1 | [Leader] | [Base] | [N] | X.X% |
| 2 | [Leader] | [Base] | [N] | X.X% |
...
```

#### B. Most Played Leaders
```markdown
## Most Played Leaders

| Rank | Leader | Aspects | Decks | Notes |
|------|--------|---------|-------|-------|
| 1 | [Name] | [Asp] | [N] | [Common pairings] |
...
```

#### C. Most Played Bases
```markdown
## Most Played Bases

| Rank | Base | Aspect | Decks | Notes |
|------|------|--------|-------|-------|
| 1 | [Name] | [Asp] | [N] | [Common pairings] |
...
```

### 4. Update AI Deckbuilding Context

Update metadata in `context/meta/AI-DECKBUILDING-CONTEXT.md`:

```python
def update_ai_context(analysis):
    """Update the AI deckbuilding context metadata."""

    ai_context_path = Path('context/meta/AI-DECKBUILDING-CONTEXT.md')
    content = ai_context_path.read_text(encoding='utf-8')

    # Update "Last Updated" line
    content = re.sub(
        r'\*\*Last Updated\*\*: \d{4}-\d{2}-\d{2}',
        f"**Last Updated**: {analysis['meta_snapshot']['date']}",
        content
    )

    # Update "Data Source" line
    deck_count = analysis['meta_snapshot']['decks_analyzed']
    content = re.sub(
        r'\*\*Data Source\*\*: \d+ tournament decklists',
        f"**Data Source**: {deck_count} tournament decklists from melee.gg + comprehensive card database",
        content
    )

    ai_context_path.write_text(content, encoding='utf-8')
```

---

## Formatting Script Template

Use existing `scripts/format_tournament_decks.py` or create enhanced version:

```bash
python3 scripts/format_tournament_decks.py data/raw/tournaments/validated_decks.json
```

**Script workflow:**
1. Load validated decks and analysis JSON
2. Group decks by leader/base pairing
3. Generate individual deck markdown files
4. Update aggregate meta documents
5. Report files created/updated

---

## Output Files

| File Pattern | Location | Description |
|-------------|----------|-------------|
| `[leader]_[base].md` | `context/meta/decks/` | Individual deck files (50-100 files) |
| `swu-competitive-archetypes.md` | `context/meta/` | Updated archetype guide |
| `swu-leader-base-guide.md` | `context/meta/` | Updated pairing statistics |
| `AI-DECKBUILDING-CONTEXT.md` | `context/meta/` | Updated metadata only |

---

## Success Criteria

✅ Individual deck files created for top 50+ pairings
✅ All deck files follow consistent markdown structure
✅ Competitive archetypes document updated with fresh data
✅ Leader/base guide updated with fresh statistics
✅ AI context metadata updated (date, deck count)
✅ All markdown properly formatted and validated

---

## Markdown Quality Checklist

For each generated markdown file:

- [ ] Proper heading hierarchy (# → ## → ###)
- [ ] Tables properly formatted with aligned columns
- [ ] Code blocks use correct syntax (```markdown)
- [ ] Lists use consistent formatting (- or 1.)
- [ ] Card names match exactly from database
- [ ] Statistics rounded appropriately (1 decimal for percentages)
- [ ] No trailing whitespace
- [ ] Consistent line breaks between sections
- [ ] Special characters properly escaped

---

## Sample Output Structure

```
context/meta/
├── decks/
│   ├── han_solo_worth_the_risk_jedha_city.md
│   ├── luke_skywalker_faithful_friend_jedi_temple.md
│   ├── darth_vader_dark_lord_of_the_sith_kestro_city.md
│   ├── ... (50-100 more deck files)
├── swu-competitive-archetypes.md (updated)
├── swu-leader-base-guide.md (updated)
├── swu-deckbuilding-principles.md (unchanged)
└── AI-DECKBUILDING-CONTEXT.md (metadata updated)
```

---

## Archetype Description Templates

**Aggro:**
```
This aggressive archetype focuses on early pressure through efficient low-cost units.
The gameplan revolves around establishing board control by turns 2-3 and applying
constant pressure to close out games quickly before opponents can stabilize.
```

**Midrange:**
```
This balanced archetype leverages efficient units across the curve to maintain board
presence. The strategy involves trading resources efficiently in the early game while
deploying powerful mid-game threats to take control and close out the game.
```

**Control:**
```
This control-oriented archetype focuses on removal, disruption, and card advantage.
The gameplan involves surviving the early game through efficient removal while
accumulating resources to deploy powerful late-game threats.
```

**Ramp:**
```
This resource-acceleration archetype uses ramp cards to deploy expensive threats
ahead of schedule. The strategy involves generating extra resources through cards
like Millennium Falcon and Tech to power out game-winning units by turn 4-5.
```

---

## Troubleshooting

### Issue: Too many individual deck files
**Solution:** Limit to pairings with 5+ appearances, or top 50 by frequency

### Issue: Card statistics don't add up to 50 cards
**Cause:** Variations across different decklists
**Solution:** Document as "average deck composition" with ranges

### Issue: Markdown tables misaligned
**Solution:** Use consistent column widths, pad with spaces

### Issue: Special characters break markdown
**Solution:** Escape pipes in card names: `Millennium Falcon \| Piece of Junk`

---

## Post-Generation Validation

After generating all markdown files:

```bash
# Count deck files created
ls -1 context/meta/decks/*.md | wc -l

# Validate markdown syntax (if tool available)
markdownlint context/meta/*.md

# Check for broken links or references
grep -r "](.*\.md)" context/meta/ | grep -v "^Binary"
```

---

## Next Steps
After completing this phase, proceed to cleanup (Phase 6 in main command) to archive data and remove temporary files.
