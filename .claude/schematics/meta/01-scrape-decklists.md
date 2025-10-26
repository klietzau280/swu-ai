# Schematic 01: Scrape Tournament Decklists

## Objective
Download and parse 200 tournament decklists from melee.gg using the existing `scrape_with_curl.sh` script.

---

## Prerequisites
- Completed **00-fetch-tournament-urls.md**
- `data/raw/tournaments/melee_urls.txt` exists with at least 200 URLs
- `scripts/scrape_with_curl.sh` is executable
- `bash`, `curl`, `grep`, `sed` commands available

---

## Script Overview

The existing `scripts/scrape_with_curl.sh` script:
- Reads URLs from `data/raw/tournaments/melee_urls.txt`
- Processes first 200 URLs (configurable via `max_to_process` variable)
- Downloads HTML for each decklist
- Caches HTML to avoid re-fetching
- Extracts card data using grep/sed
- Outputs consolidated JSON file

---

## Step-by-Step Instructions

### 1. Verify Prerequisites

Check that the URL file exists and has sufficient URLs:

```bash
wc -l data/raw/tournaments/melee_urls.txt
```

Expected: At least 200 lines

### 2. Make Script Executable

```bash
chmod +x scripts/scrape_with_curl.sh
```

### 3. Run the Scraper

Execute the scraping script:

```bash
./scripts/scrape_with_curl.sh
```

**Processing details:**
- Script will process first 200 URLs from `melee_urls.txt`
- Downloads HTML for each decklist (with 0.5s delay between requests)
- Caches HTML in `data/raw/tournaments/processed/[uuid].html`
- Shows progress: `[1/200] Processing: https://...`
- Success indicator: `✓ Success: [Leader] / [Base] (50 cards)`

**Expected runtime:**
- ~2-3 minutes for 200 decklists (with caching)
- Slower on first run, faster on subsequent runs with cached HTML

### 4. Verify Output

The script creates a timestamped JSON file:

```bash
ls -lh data/raw/tournaments/tournament_decks_*.json
```

Expected output file:
- Filename: `tournament_decks_YYYYMMDD_HHMMSS.json`
- Size: ~500KB - 2MB for 200 decks

### 5. Validate JSON Structure

Check JSON is valid and inspect structure:

```bash
# Pretty print first deck
jq '.[0]' data/raw/tournaments/tournament_decks_*.json
```

**Expected JSON structure per deck:**
```json
{
  "url": "https://melee.gg/Decklist/View/...",
  "uuid": "12345678-1234-1234-1234-123456789abc",
  "scraped_at": "2025-10-26T12:34:56-07:00",
  "deck_name": "Deck Name from Title",
  "player": "Player Name",
  "leader": "Han Solo, Worth the Risk",
  "base": "Jedha City",
  "deck_size": 50,
  "cards": [
    {"count": 3, "name": "Millennium Falcon | Piece of Junk"},
    {"count": 2, "name": "Chewbacca | Faithful First Mate"},
    ...
  ]
}
```

### 6. Generate Summary Statistics

If `jq` is available, the script automatically shows:
- Top 5 leaders
- Top 5 bases

Manually verify deck count:

```bash
jq 'length' data/raw/tournaments/tournament_decks_*.json
```

Expected: 200 (or slightly less if some URLs failed)

---

## Output Files

| File | Location | Description |
|------|----------|-------------|
| `tournament_decks_[timestamp].json` | `data/raw/tournaments/` | Consolidated JSON with all scraped decklists |
| `[uuid].html` | `data/raw/tournaments/processed/` | Cached HTML for each decklist (200 files) |

---

## JSON Schema

Each decklist object contains:

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `url` | string | Original melee.gg URL | `https://melee.gg/Decklist/View/...` |
| `uuid` | string | Unique identifier from URL | `12345678-1234-...` |
| `scraped_at` | string | ISO 8601 timestamp | `2025-10-26T12:34:56-07:00` |
| `deck_name` | string | Deck title from page | `Han Solo - Jedha City` |
| `player` | string | Player name | `John Doe` |
| `leader` | string | Leader card name | `Han Solo, Worth the Risk` |
| `base` | string | Base card name | `Jedha City` |
| `deck_size` | integer | Total cards (excluding leader/base) | `50` |
| `cards` | array | List of card objects with count and name | `[{"count": 3, "name": "..."}]` |

---

## Success Criteria

✅ JSON file created with timestamp
✅ Contains 180-200 decklist objects (some URLs may fail)
✅ Each deck has leader, base, and ~50 cards
✅ Success rate > 90% (check script output)
✅ JSON is valid (jq can parse it)

---

## Troubleshooting

### Issue: Script fails with "URL file not found"
**Solution:** Run **00-fetch-tournament-urls.md** first to create `melee_urls.txt`

### Issue: Many "✗ Failed to fetch" messages
**Possible causes:**
- Network connectivity issues
- melee.gg rate limiting
- Invalid URLs

**Solutions:**
1. Check internet connection
2. Increase delay between requests (edit `sleep 0.5` in script)
3. Re-run script (it will skip cached URLs)

### Issue: Cards contain HTML entities (&#39;, &#206;)
**Status:** Expected - these will be normalized in validation phase (02-validate-decklists.md)

### Issue: Deck size is not 50
**Status:** Expected - some tournament decks may have errors. Validation phase will flag these.

### Issue: Leader/base extraction incorrect
**Example:** Both leader and base show same card
**Solution:** Validation phase will cross-reference against card database to correct categorization

---

## Script Customization (Optional)

To scrape more or fewer decklists, edit `scripts/scrape_with_curl.sh`:

```bash
# Change this line (around line 32)
max_to_process=200  # Increase to 500 for more comprehensive analysis
```

---

## Performance Notes

**Caching behavior:**
- HTML files are cached in `processed/` directory
- Re-running the script will skip cached URLs
- To force fresh download, delete cached HTML:
  ```bash
  rm -rf data/raw/tournaments/processed/*.html
  ```

**Rate limiting:**
- Script includes 0.5s delay between requests
- Respects melee.gg server capacity
- Do not reduce delay below 0.3s

---

## Next Steps
Proceed to **02-validate-decklists.md** to cross-reference scraped data against the card database.
