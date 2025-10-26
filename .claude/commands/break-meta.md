# Break the Meta - Tournament Deck Analysis

Analyze Star Wars Unlimited tournament decklists to identify competitive meta patterns, archetypes, and deck strategies.

This command fetches tournament data, validates it against the card database, analyzes patterns, and updates meta documentation.

---

## Phase 1: Fetch Tournament URLs

Read `.claude/schematics/meta/00-fetch-tournament-urls.md` for complete instructions.

Extract decklist URLs from the SWU Competitive Hub:

1. Fetch the decklists page from swu-competitivehub.com
2. Extract all melee.gg decklist URLs
3. Save to `data/raw/tournaments/melee_urls.txt`
4. Report total URLs found

---

## Phase 2: Scrape Tournament Decklists

Read `.claude/schematics/meta/01-scrape-decklists.md` for complete instructions.

Use the existing scraping infrastructure to download 200 tournament decklists:

1. Run `./scripts/scrape_with_curl.sh` (processes first 200 URLs)
2. Script will create `data/raw/tournaments/tournament_decks_[timestamp].json`
3. Verify JSON structure and card counts
4. Report scraping statistics (success rate, total decks, total cards)

---

## Phase 3: Validate Decklists

Read `.claude/schematics/meta/02-validate-decklists.md` for complete instructions.

Cross-reference scraped decklists against card database to ensure accuracy:

1. Build card lookup database from `context/{sor,shd,twi,jtl,lof,sec}.md`
2. Validate each deck's leader and base are real cards of correct type
3. Validate all mainboard cards exist in card database
4. Flag any missing, misidentified, or problematic entries
5. Create validated output file: `data/raw/tournaments/validated_decks.json`
6. Report validation statistics (pass rate, errors found, corrections made)

**Key validation checks:**
- Leader must be from "Leaders" section of a set markdown
- Base must be from "Bases" section of a set markdown
- All cards must match exact names from set markdowns
- Deck size must be 50 cards (excluding leader/base)

---

## Phase 4: Discover Hidden Combos and Meta-Breaking Synergies

Read `.claude/schematics/meta/03-discover-combos.md` for complete instructions.

**This is where AI breaks the meta!** Analyze all cards across 6 sets to find unexploited synergies and innovative strategies:

```bash
python3 scripts/discover_combos.py
```

**Discovery targets:**
- Hidden combos with <5% meta representation
- Keyword synergies (Ambush chains, Coordinate loops, Restore value)
- Cost-cheating packages and resource acceleration
- Counter-meta tech cards that punish popular archetypes
- Trait-based exploitation across all sets
- Under-represented powerful cards
- Epic Action optimal setups

**Output:**
- `data/raw/tournaments/combo_analysis.json` - All discovered combos and synergies
- 3-5 innovative "meta-breaking" deck concepts
- Power level ratings and meta positioning analysis

**Key insight:** This phase goes beyond copying tournament decks - it discovers what humans haven't tried yet!

---

## Phase 5: Analyze Tournament Data

Read `.claude/schematics/meta/05-analyze-tournament-data.md` for complete instructions.

Process validated decklists to extract competitive patterns:

Run analysis using existing Python scripts or create new analysis:

```bash
python3 scripts/analyze_decks.py data/raw/tournaments/validated_decks.json
```

**Analysis outputs:**
- Top 20 leader/base pairings (with frequency and win rates if available)
- Top 15 most-played leaders
- Top 15 most-played bases
- Most-played cards by aspect (Aggression, Cunning, Vigilance, Command, Heroism, Villainy)
- Common card packages (cards that frequently appear together)
- Mana curve distributions by archetype
- Archetype identification (aggro, midrange, control, ramp, combo)

---

## Phase 6: Format Meta Documents

Read `.claude/schematics/meta/06-format-meta-documents.md` for complete instructions.

Update meta documentation with fresh tournament data:

```bash
python3 scripts/format_tournament_decks.py data/raw/tournaments/validated_decks.json
```

**Files to create/update:**

1. **Individual Deck Files** - `context/meta/decks/[leader_name]_[base_name].md`
   - One file per unique leader/base pairing
   - Include full decklist, strategy notes, card breakdown
   - Use slugified filenames for consistency

2. **Aggregate Meta Documents:**
   - `context/meta/swu-competitive-archetypes.md` - Updated archetype data
   - `context/meta/swu-leader-base-guide.md` - Updated pairing statistics
   - Preserve existing structure, replace data sections

3. **Update AI Context** - `context/meta/AI-DECKBUILDING-CONTEXT.md`
   - Update "Last Updated" timestamp
   - Update data source line with new deck count

---

## Phase 7: Cleanup

After all markdown files are created:

1. Archive the validated JSON: move to `data/archives/validated_decks_[date].json`
2. Keep `melee_urls.txt` for future incremental updates
3. Clean up temporary HTML files in `data/raw/tournaments/processed/`

---

## Final Report

After all work completes, provide a comprehensive summary:

**Scraping Stats:**
- Total URLs found
- Decklists successfully scraped
- Scraping success rate

**Validation Stats:**
- Decks validated successfully
- Validation errors found and corrected
- Cards flagged as missing/unknown

**Combo Discovery:**
- Number of hidden combos identified
- Power level ratings (average innovation score)
- Top 3 meta-breaking deck concepts
- Counter-meta tech recommendations

**Meta Analysis:**
- Top 5 leader/base pairings with frequencies
- Top 5 most-played cards
- Number of distinct archetypes identified
- Breakdown by archetype (aggro/midrange/control/ramp counts)

**Files Created:**
- Number of individual deck markdown files
- Updated aggregate meta documents
- Archive location for validated data

**Any errors or issues encountered**

---

## Expected Output

- **Individual deck files**: `context/meta/decks/*.md` (~50-100 files)
- **Updated meta docs**: `context/meta/swu-competitive-archetypes.md`, `swu-leader-base-guide.md`
- **Archive**: `data/archives/validated_decks_[date].json`

Total: 50-100 deck files + 2 updated meta analysis files
