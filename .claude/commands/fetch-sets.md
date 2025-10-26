# Fetch Star Wars Unlimited Card Sets

Fetch all 6 Star Wars Unlimited card sets from the API and format them into markdown documentation.

## Phase 1: Fetch Raw Data

Read `.claude/schematics/00-fetch-raw-data.md` for the complete list of endpoints and requirements.

For each of the 6 sets (sor, shd, twi, jtl, lof, sec):

1. Create `data/raw/` directory if it doesn't exist
2. Use curl to fetch JSON data from `https://api.swu-db.com/cards/{set-code}`
3. Save to `data/raw/{set-code}.json`
4. Verify the file contains valid JSON and count the cards

**Sets to fetch:**
- Spark of Rebellion (sor)
- Shadows of the Galaxy (shd)
- Twilight of the Republic (twi)
- Jump to Lightspeed (jtl)
- Legends of the Force (lof)
- Secrets of Power (sec)

## Phase 2: Format Markdown

Read `.claude/schematics/01-format-markdown.md` for the complete formatting requirements.

Run the formatting script to process all sets:

```bash
python3 scripts/format_cards.py
```

The script (`scripts/format_cards.py`) will automatically:

1. Parse the JSON card data from `data/raw/`
2. Group cards by type (Leaders, Bases, Units, Events, Upgrades)
3. Within each type, organize by cost (ascending)
4. Create markdown file at `context/{set-code}.md` with:
   - Metadata header (set name, fetch date, card count)
   - Organized sections with markdown tables
   - Appropriate columns for each card type
   - Clean formatting of abilities and text

## Phase 3: Cleanup

After all markdown files are created:

1. Delete all temporary JSON files from `data/raw/`
2. Optionally remove the `data/raw/` directory if empty

## Final Report

After all work completes, provide a summary including:
- Total cards fetched per set
- Overall card count across all 6 sets
- File locations for markdown files in `context/`
- Confirmation that temporary JSON files were deleted
- Any errors or issues encountered

## Expected Output

- **Markdown files**: `context/{sor,shd,twi,jtl,lof,sec}.md`

Total: 6 markdown files (temporary JSON files deleted after processing)
