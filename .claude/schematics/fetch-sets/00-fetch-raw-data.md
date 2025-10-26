# Phase 1: Fetch Raw Data from API

This schematic fetches card data from the Star Wars Unlimited API for all 6 sets.

## Sets to Fetch

1. **Spark of Rebellion** (sor) - https://api.swu-db.com/cards/sor
2. **Shadows of the Galaxy** (shd) - https://api.swu-db.com/cards/shd
3. **Twilight of the Republic** (twi) - https://api.swu-db.com/cards/twi
4. **Jump to Lightspeed** (jtl) - https://api.swu-db.com/cards/jtl
5. **Legends of the Force** (lof) - https://api.swu-db.com/cards/lof
6. **Secrets of Power** (sec) - https://api.swu-db.com/cards/sec

## Execution Steps

1. Create `data/raw/` directory if it doesn't exist
2. Use curl to fetch JSON data from each endpoint in parallel
3. Save each response to `data/raw/{set-code}.json`
4. Verify each file contains valid JSON

**CRITICAL**: Fetch all 6 sets in parallel using multiple curl commands in a single message for optimal performance.

### Fetch Commands

```bash
mkdir -p data/raw
curl -o data/raw/sor.json https://api.swu-db.com/cards/sor
curl -o data/raw/shd.json https://api.swu-db.com/cards/shd
curl -o data/raw/twi.json https://api.swu-db.com/cards/twi
curl -o data/raw/jtl.json https://api.swu-db.com/cards/jtl
curl -o data/raw/lof.json https://api.swu-db.com/cards/lof
curl -o data/raw/sec.json https://api.swu-db.com/cards/sec
```

## Success Criteria

- `data/raw/` directory contains 6 JSON files
- Each JSON file contains valid card data array
- No fetch errors reported

## Next Step

After all files are fetched, proceed to `01-format-markdown.md`
