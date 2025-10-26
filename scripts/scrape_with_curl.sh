#!/bin/bash
# Star Wars Unlimited Decklist Scraper using curl and grep
# Scrapes melee.gg decklists without requiring Python packages

set -euo pipefail

OUTPUT_DIR="data/raw/tournaments"
URL_FILE="${OUTPUT_DIR}/melee_urls.txt"
PROCESSED_DIR="${OUTPUT_DIR}/processed"
JSON_OUTPUT="${OUTPUT_DIR}/tournament_decks_$(date +%Y%m%d_%H%M%S).json"

mkdir -p "$PROCESSED_DIR"

# Check if URL file exists
if [[ ! -f "$URL_FILE" ]]; then
    echo "Error: URL file not found at $URL_FILE"
    echo "Run: curl -s 'https://www.swu-competitivehub.com/decklists/' | grep -oP 'https://melee\.gg/Decklist/View/[a-f0-9-]+' | sort -u > $URL_FILE"
    exit 1
fi

echo "Starting decklist scraper..."
echo "Output: $JSON_OUTPUT"
echo ""

# Start JSON array
echo "[" > "$JSON_OUTPUT"
first=true

# Read URLs and process
total=$(wc -l < "$URL_FILE")
count=0
max_to_process=200  # Process first 200 for analysis

while IFS= read -r url && [[ $count -lt $max_to_process ]]; do
    count=$((count + 1))
    echo "[$count/$max_to_process] Processing: $url"

    # Extract UUID from URL
    uuid=$(echo "$url" | grep -oP '[a-f0-9-]{36}$')
    html_file="${PROCESSED_DIR}/${uuid}.html"

    # Fetch if not already cached
    if [[ ! -f "$html_file" ]]; then
        curl -s "$url" > "$html_file" 2>/dev/null || {
            echo "  ✗ Failed to fetch"
            continue
        }
        sleep 0.5  # Be nice to the server
    fi

    # Extract data
    leader_base=$(grep -E "^\s*1\s+.*\|" "$html_file" | head -2 | sed 's/^[[:space:]]*1[[:space:]]*//' || echo "")
    leader=$(echo "$leader_base" | head -1 | sed 's/[[:space:]]*$//')
    base=$(echo "$leader_base" | tail -1 | sed 's/[[:space:]]*$//')

    # Extract player name from meta tag
    player=$(grep -oP '<meta content="[^"]*-\s*\K[^-"]*(?=\s*-[^"]*STAR WARS)' "$html_file" | head -1 || echo "Unknown")

    # Extract deck name from title
    deck_name=$(grep -oP '<title>\K[^|]*(?=\s*\||</title>)' "$html_file" | head -1 || echo "Unknown")

    # Extract all cards (excluding leader/base which are single copies at start)
    cards=$(grep -E "^\s*[0-9]+\s+.*\|" "$html_file" | tail -n +3 | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')

    # Count total cards
    deck_size=0
    card_json=""
    while IFS= read -r card_line; do
        if [[ -z "$card_line" ]]; then
            continue
        fi
        count_val=$(echo "$card_line" | grep -oP '^\d+')
        card_name=$(echo "$card_line" | sed 's/^[0-9]*[[:space:]]*//' | sed 's/&#39;/'"'"'/g')
        deck_size=$((deck_size + count_val))

        # Build card JSON
        if [[ -n "$card_json" ]]; then
            card_json="${card_json},"
        fi
        card_json="${card_json}{\"count\":${count_val},\"name\":\"${card_name}\"}"
    done <<< "$cards"

    # Build JSON object for this decklist
    if [[ "$first" != "true" ]]; then
        echo "," >> "$JSON_OUTPUT"
    fi
    first=false

    cat >> "$JSON_OUTPUT" <<EOF
  {
    "url": "$url",
    "uuid": "$uuid",
    "scraped_at": "$(date -Iseconds)",
    "deck_name": "$deck_name",
    "player": "$player",
    "leader": "$leader",
    "base": "$base",
    "deck_size": $deck_size,
    "cards": [$card_json]
  }
EOF

    echo "  ✓ Success: $leader / $base ($deck_size cards)"

done < "$URL_FILE"

# Close JSON array
echo "" >> "$JSON_OUTPUT"
echo "]" >> "$JSON_OUTPUT"

echo ""
echo "============================================"
echo "Scraping complete!"
echo "Processed: $count decklists"
echo "Output: $JSON_OUTPUT"
echo "============================================"

# Print summary
if command -v jq &> /dev/null; then
    echo ""
    echo "Top 5 Leaders:"
    jq -r '.[].leader' "$JSON_OUTPUT" | sort | uniq -c | sort -rn | head -5
    echo ""
    echo "Top 5 Bases:"
    jq -r '.[].base' "$JSON_OUTPUT" | sort | uniq -c | sort -rn | head -5
else
    echo ""
    echo "Install 'jq' for summary statistics"
fi
