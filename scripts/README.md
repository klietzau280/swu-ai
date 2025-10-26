# Scripts

This directory contains utility scripts for processing Star Wars Unlimited card data and competitive decklists.

---

## Competitive Decklist Scripts

### scrape_with_curl.sh

Scrapes tournament decklists from melee.gg using curl (no Python dependencies required).

**Usage:**

```bash
./scripts/scrape_with_curl.sh
```

**Prerequisites:**
- curl (installed by default on most systems)
- `data/raw/tournaments/melee_urls.txt` file with URLs to scrape

**Output:**
- `data/raw/tournaments/tournament_decks_[timestamp].json` - Scraped decklists in JSON format

**Configuration:**
- Edit `max_to_process` variable in script to change number of decklists to scrape
- Default: 200 decklists

---

### fetch_decklist_urls.py

Fetches decklist URLs from the SWU Competitive Hub website.

**Usage:**

```bash
python3 scripts/fetch_decklist_urls.py
```

**Prerequisites:**
- Python 3.x
- requests library: `pip install requests beautifulsoup4`

**Output:**
- `data/raw/tournaments/decklist_urls.json` - List of melee.gg URLs

**Note:** If Python packages are unavailable, use curl directly:
```bash
curl -s "https://www.swu-competitivehub.com/decklists/" | \
  grep -oP 'https://melee\.gg/Decklist/View/[a-f0-9-]+' | \
  sort -u > data/raw/tournaments/melee_urls.txt
```

---

### analyze_decks.py

Analyzes scraped tournament decklists to extract competitive patterns.

**Usage:**

```bash
python3 scripts/analyze_decks.py data/raw/tournaments/tournament_decks_*.json
```

**Prerequisites:**
- Python 3.x (no additional packages required)

**Output:**
- Console: Comprehensive analysis report
  - Top archetypes (leader/base pairings)
  - Most played cards
  - Archetype core packages
- JSON files:
  - `data/raw/tournaments/archetypes.json`
  - `data/raw/tournaments/card_frequency.json`
  - `data/raw/tournaments/archetype_cores.json`

**Features:**
- Identifies top 20 archetypes by frequency
- Calculates card inclusion rates
- Extracts core packages (50%+ inclusion in archetype)
- Provides deck building insights

---

### format_tournament_decks.py

Converts scraped tournament decklists from JSON into individual markdown files.

**Usage:**

```bash
python3 scripts/format_tournament_decks.py
```

**Prerequisites:**
- Python 3.x (no additional packages required)
- Tournament deck JSON file in `data/raw/tournaments/`

**Output:**
- `context/meta/decks/` - 200+ individual deck markdown files
- `context/meta/tournament-decks-index.md` - Index file with archetype breakdown

**Features:**
- Creates one markdown file per decklist
- Organizes cards by type (units, events/upgrades)
- Includes player names and tournament sources
- Generates comprehensive index with frequency analysis
- Sanitizes filenames for filesystem compatibility

---

### scrape_decklists.py

Python-based alternative scraper (requires beautifulsoup4).

**Usage:**

```bash
python3 scripts/scrape_decklists.py
```

**Prerequisites:**
- Python 3.x
- requests, beautifulsoup4: `pip install requests beautifulsoup4`

**Note:** Use `scrape_with_curl.sh` if Python packages are unavailable.

---

## Card Data Scripts

### format_cards.py

Formats raw JSON card data from the Star Wars Unlimited API into well-organized markdown documentation.

### Usage

```bash
python3 scripts/format_cards.py
```

### Prerequisites

- Python 3.x
- Raw JSON data files in `data/raw/` directory (fetched from API)

### Input

Reads JSON files from `data/raw/`:
- `sor.json` - Spark of Rebellion
- `shd.json` - Shadows of the Galaxy
- `twi.json` - Twilight of the Republic
- `jtl.json` - Jump to Lightspeed
- `lof.json` - Legends of the Force
- `sec.json` - Secrets of Power

### Output

Creates formatted markdown files in `context/`:
- `sor.md` - Spark of Rebellion cards
- `shd.md` - Shadows of the Galaxy cards
- `twi.md` - Twilight of the Republic cards
- `jtl.md` - Jump to Lightspeed cards
- `lof.md` - Legends of the Force cards
- `sec.md` - Secrets of Power cards

### Features

- Groups cards by type (Leaders, Bases, Units, Events, Upgrades)
- Sorts cards by cost within each type
- Formats abilities with proper line breaks
- Includes metadata header with set info
- Creates properly aligned markdown tables
- Handles missing/optional fields gracefully

### Example Output Format

```markdown
# Spark of Rebellion

**Set Code:** sor
**Fetched:** 2025-10-26
**Total Cards:** 510

## Leaders

| Name | Cost | HP | Power | Aspects | Abilities |
|------|------|-------|-------|---------|-----------|
| ... | ... | ... | ... | ... | ... |

## Units

| Name | Cost | HP | Power | Arena | Aspects | Traits | Abilities |
|------|------|-------|-------|-------|---------|--------|-----------|
| ... | ... | ... | ... | ... | ... | ... | ... |
```
