# Provenance

Retrieved 10 December 2026 via POST https://api.bls.gov/publicAPI/v2/timeseries/data/ with `seriesid` set to the eight codes in `data/series.csv` plus trial `CUUR0000SARC`; `startyear`/`endyear` were 2000/2009, 2010/2019, and 2020/2026. The trial series was excluded because it has no January 2000 observation. Raw responses are preserved byte-for-byte in `archive/bls-*.json`. All returned statuses were REQUEST_SUCCEEDED. The 2000–2009 response warns that no data are available for the trial series before December 2009; no selected series is affected.

The API returned October 2026 as the latest month for all selected series. The package does not invent a November release or use the calendar year as a data date. The date at the start of each month is the CSV convention for a monthly observation.

`archive/metadata-manifest.json` records URL and SHA-256 for downloaded source metadata pages. `archive/CUUR*.html` comes from the BLS's own series report pages and confirms titles and base periods. BLS www.bls.gov prose pages rejected direct HTTP downloads (403) but were read through the browsing tool; the cited URLs are recorded in README and FACT. St Louis Fed and Richmond Fed explanatory articles were downloaded successfully for the accompanying draft, not used as data inputs.

See FACT.md for definitions, missing observations, exact headline arithmetic and the public-domain statement. Re-running `python3 scripts/build.py` requires only these archived responses and Python's standard library. The source values are floats at their published precision; derived fields retain full calculation precision and are rounded only in reader text/charts.
