# Schematic 00: Fetch Tournament URLs

## Objective
Extract decklist URLs from the SWU Competitive Hub website to identify tournament-level decks for meta analysis.

---

## Prerequisites
- `curl` command available
- `grep` with Perl regex support (`-oP` flag)
- Write access to `data/raw/tournaments/` directory

---

## Step-by-Step Instructions

### 1. Create Output Directory
```bash
mkdir -p data/raw/tournaments
```

### 2. Fetch Decklists Page
Fetch the main decklists page from SWU Competitive Hub:

```bash
curl -s 'https://www.swu-competitivehub.com/decklists/' > data/raw/tournaments/decklists_page.html
```

**Expected output:**
- HTML file containing links to melee.gg decklist pages
- File size: ~500KB - 2MB (varies based on content)

### 3. Extract Melee.gg URLs
Parse the HTML to extract all unique melee.gg decklist URLs:

```bash
grep -oP 'https://melee\.gg/Decklist/View/[a-f0-9-]+' data/raw/tournaments/decklists_page.html | sort -u > data/raw/tournaments/melee_urls.txt
```

**Pattern explanation:**
- `https://melee\.gg/Decklist/View/` - Base URL for melee.gg decklists
- `[a-f0-9-]+` - UUID format (lowercase hex digits and hyphens)
- `sort -u` - Remove duplicates and sort alphabetically

### 4. Verify Results
Count the total URLs found:

```bash
wc -l data/raw/tournaments/melee_urls.txt
```

**Expected count:**
- Typically 300-1000+ URLs depending on tournament season
- Minimum expected: 200 URLs

### 5. Sample Verification
Display first 5 URLs to verify format:

```bash
head -5 data/raw/tournaments/melee_urls.txt
```

**Expected format:**
```
https://melee.gg/Decklist/View/12345678-1234-1234-1234-123456789abc
https://melee.gg/Decklist/View/abcdef01-2345-6789-abcd-ef0123456789
...
```

---

## Output Files

| File | Location | Description |
|------|----------|-------------|
| `decklists_page.html` | `data/raw/tournaments/` | Raw HTML from swu-competitivehub.com |
| `melee_urls.txt` | `data/raw/tournaments/` | Extracted melee.gg URLs (one per line) |

---

## Success Criteria

✅ `melee_urls.txt` exists and contains valid URLs
✅ Each line matches pattern: `https://melee.gg/Decklist/View/[uuid]`
✅ At least 200 unique URLs extracted
✅ No duplicate URLs in file

---

## Troubleshooting

### Issue: No URLs found
**Solution:** Verify the HTML structure hasn't changed on swu-competitivehub.com. Inspect `decklists_page.html` manually.

### Issue: URLs contain HTML entities
**Solution:** Add `sed` to decode entities:
```bash
grep -oP 'https://melee\.gg/Decklist/View/[a-f0-9-]+' data/raw/tournaments/decklists_page.html | sed 's/&amp;/&/g' | sort -u > data/raw/tournaments/melee_urls.txt
```

### Issue: Connection timeout
**Solution:** Add timeout and retry:
```bash
curl -s --max-time 30 --retry 3 'https://www.swu-competitivehub.com/decklists/' > data/raw/tournaments/decklists_page.html
```

---

## Next Steps
Proceed to **01-scrape-decklists.md** to download the actual decklist data from the extracted URLs.
