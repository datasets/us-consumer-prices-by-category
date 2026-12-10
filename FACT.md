# Independent fact-check packet

Prepared 10 December 2026. Data is private/local pending the second-agent check and root publication. The parent agent independently reproduced the outline's four headline calculations from the archived BLS JSON; root should record its dataset gate verdict before making a public repository.

## What stands out

Hospital service prices more than quadrupled between January 2000 and October 2026, while the television price index fell 98%. Overall consumer prices roughly doubled.

Exact inputs and calculation:

| Series | January 2000 | October 2026 | Formula | Result |
|---|---:|---:|---|---:|
| Hospital services, CUUR0000SEMD01 | 112.6 | 466.615 | 100 × (466.615 / 112.6 − 1) | +314.4005328596803% |
| Televisions, CUUR0000SERA01 | 5115.9 | 98.893 | 100 × (98.893 / 5115.9 − 1) | −98.06694814206689% |
| All items, CUUR0000SA0 | 168.8 | 337.511 | 100 × (337.511 / 168.8 − 1) | +99.94727488151658% |

A quadrupling is a 300% rise; the hospital series rose 314%, to 4.144 times its baseline. Television's native source index is now December 2024=100 (BLS rebase in May 2026). Every value comes from the same retrieved vintage, so no rebasing discontinuity is introduced.

## Reproduction

Run `python3 scripts/build.py`. The output prints every endpoint and computed percentage. It rebuilds `data/monthly.csv`, `data/comparison.csv` and `data/series.csv` from `archive/bls-2000-2009.json`, `archive/bls-2010-2019.json` and `archive/bls-2020-2026.json`, without accessing the network.

An independent scan should select `seriesID` from each JSON, match `year` and `period` (`2000`/`M01`, `2019`/`M12`, `2026`/`M10`), read `value`, then divide. Do not copy the chart labels or rely on the derived comparison table alone.

## Definitions and missing data

All eight series are CPI-U, U.S. city average, not seasonally adjusted. `archive/CUUR*.html` preserves the primary BLS series reports, including category names and original index bases. The BLS item-publication-level page uses an older childcare name; the actual current series report says “Day care and preschool”, which is retained here.

There are 322 months × 8 series = 2,576 rows; 10 missing index values and 2,566 observed values. October 2025 is missing across all eight series (the source returns `-`); hospital services additionally has no API observations for October 2022 and August 2024. The builder inserts those two absent rows as blanks and preserves available BLS footnotes. No interpolation. Raw API also contains a trial recreation-commodities series that begins in 2009; it was excluded because it lacks the comparison baseline.

Hospital services is not all healthcare and not patient out-of-pocket bills. TV is a price index incorporating BLS historical quality-adjustment methods, not an average selling price. Tuition includes selected financial-aid adjustments and excludes room and board. None of these price series measures household income or welfare.

## Licence and upkeep

US-PD. BLS states: “everything that we publish, both in hard copy and electronically, is in the public domain” (18 words), excluding previously copyrighted photographs and illustrations. Source: https://www.bls.gov/opub/copyright-information.htm, read 10 December 2026. The CSVs contain statistical data, no images or logos. Frozen snapshot dated 2026-12-10; observation coverage ends 2026-10.

## Validation

`node /Users/rgrp/src/datasets/datapressr/scripts/dataset-check.mjs /Users/rgrp/.cache/astra-sprint/stories/us-consumer-prices-by-category --new --prepublish`: 0 errors, 0 warnings on 10 December 2026. Repository has check-on-push workflow invoking the shared checker including data-health; no scheduled refresh for this frozen snapshot.

## Second-agent release check

Reviewer: astra-stories root, independent of the dataset writer, 10 December 2026. Headline calculations independently recomputed from source JSON (consumer prices) or the separate CPI CSV (minimum wage), with source definitions and BLS public-domain terms checked. Verdict: PASS for dataset release. Deterministic Core checker rerun by reviewer: zero errors and zero warnings, including name availability. No story-publication approval is implied.
