# OLX Search Scraper (Car Cover example)

Scrapes search results from **OLX India** (https://www.olx.in) for a given query (default: `car cover`) and saves them to CSV and JSON.

> ⚠️ **Use responsibly**. Respect OLX's Terms of Service and robots.txt. This script is for educational purposes. Do not overload their servers. Add delays, and avoid running frequently.

## Features
- Search any query (default: `car cover`).
- Paginates through results (`--max-pages`).
- Extracts: title, price, location, date, link, listing id, and (if available) thumbnail image.
- Saves to `data/olx_results.csv` and `data/olx_results.json`.
- Simple retry logic + random delays to be polite.

## Quickstart

```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run (default query: 'car cover', up to 3 pages)
python scraper.py

# 4) Custom query, location filter, pages, and output prefix
python scraper.py --query "car cover" --location "Delhi" --max-pages 5 --out-prefix data/olx_car_cover_delhi
```

## Arguments
```
--query        Search query (default: "car cover")
--location     (Optional) Location string to append to the search (best-effort)
--max-pages    Pages to fetch (default: 3)
--delay        Base delay between requests in seconds (default: 2)
--out-prefix   Output file prefix (default: data/olx_results)
```

## Output
- `data/olx_results.csv` – tabular results
- `data/olx_results.json` – list of objects

## Notes on Selectors
OLX changes its frontend often. The scraper includes multiple fallback selectors:
- `data-aut-id="itemBox"` (legacy)
- cards with links under `a[href*="/item/"]`
- common fields like price/title are found via `data-aut-id` or semantic class names

If parsing fails, update the CSS selectors in `parse_listings()` accordingly.

## Legal / Ethics
- Check OLX's terms and **only scrape if allowed**.
- Use reasonable delays (`--delay`) and small `--max-pages`.
- This code is provided **as-is** without any warranty.
