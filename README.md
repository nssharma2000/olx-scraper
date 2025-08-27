# OLX Search Scraper (Car Cover example)

Scrapes search results from **OLX India** (https://www.olx.in) for a given query (default: `car cover`) and saves them to CSV and JSON.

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
