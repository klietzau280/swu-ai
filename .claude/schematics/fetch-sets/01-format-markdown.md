# Phase 2: Format Markdown Files

This schematic formats the raw JSON card data into readable markdown documentation.

## Sets to Format

1. **Spark of Rebellion** (sor)
2. **Shadows of the Galaxy** (shd)
3. **Twilight of the Republic** (twi)
4. **Jump to Lightspeed** (jtl)
5. **Legends of the Force** (lof)
6. **Secrets of Power** (sec)

## Execution Steps

Use the provided Python script to format all sets:

```bash
python3 scripts/format_cards.py
```

The script will automatically:

1. Read and parse the JSON card data from `data/raw/`
2. Group cards by type (Leaders, Bases, Units, Events, Upgrades)
3. Within each type, sort by cost (ascending)
4. Create markdown file at `context/{set-code}.md`
5. Format with tables and sections

**Script Location:** `scripts/format_cards.py`

## Output Format Requirements

Each markdown file should include:

### Metadata Header
```markdown
# {Set Name}

**Set Code:** {set-code}
**Fetched:** {date}
**Total Cards:** {count}
```

### Organization
- Cards grouped by type in this order:
  1. Leaders
  2. Bases
  3. Units
  4. Events
  5. Upgrades
- Within each type, sorted by cost (low to high)

### Table Columns

**Leaders:**
- Name | Cost | HP | Power | Aspects | Abilities

**Bases:**
- Name | Cost | HP | Aspects | Abilities

**Units:**
- Name | Cost | HP | Power | Arena | Aspects | Traits | Abilities

**Events:**
- Name | Cost | Aspects | Abilities

**Upgrades:**
- Name | Cost | HP Bonus | Power Bonus | Aspects | Abilities

### Formatting Rules
- Use markdown tables with proper alignment
- Clean formatting of abilities and rules text
- Include all relevant card attributes
- Handle missing/optional fields gracefully

## Success Criteria

- `context/` directory contains 6 markdown files
- Each file is well-formatted with tables and sections
- Card data is complete and organized logically
- All card types properly categorized and sorted
