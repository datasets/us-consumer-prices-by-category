Since 2000 US hospital service prices have quadrupled while the TV price index has fallen 98%. Eight US consumer price indexes, from televisions and groceries to hospital care, tuition and rent. Monthly data since 2000 show how far the prices of familiar purchases have diverged.

## What stands out

Hospital service prices more than quadrupled between January 2000 and October 2026, while the television price index fell 98%. Overall consumer prices roughly doubled. These are changes in price indexes, not changes in a typical hospital bill or the average checkout price of a new TV.

## Stories from this data

- [Why TVs get cheaper while hospital care gets dearer](https://datahub.io/blog/price-divide): Since 2000, US hospital prices have more than quadrupled while TVs, by the official measure, cost a fiftieth as much.

## Data

- **Monthly:** original BLS index values and each series rebased to January 2000, with percentage changes from that month. Missing observations remain blank.
- **Comparison:** changes from January 2000 and December 2019 to the latest common month, October 2026.
- **Series:** official series identifiers, category labels, original index bases and source links.

All series are the Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, not seasonally adjusted. The selection covers all items, televisions, hospital services, college tuition and fees, day care and preschool, rent of primary residence, food at home, and physicians' services. It is not the whole CPI basket or a ranking of every category.

## What the indexes measure

The television history incorporates BLS quality-adjustment methods: its fall does not mean the average amount paid for a new set fell by the same percentage. BLS introduced hedonic adjustments for televisions in 1999; its current methods table lists no explicit adjustment for that item. Hospital services includes payments by insurers as well as patients and is narrower than all medical care. Tuition includes selected financial-aid adjustments; room and board are outside that category. Rent means rent of primary residence, not house purchase prices or a new-lease-only index.

## Preparation

Downloaded from the [BLS Public Data API](https://www.bls.gov/developers/) on 10 December 2026 in three date blocks: 2000–2009, 2010–2019 and 2020–2026. October 2026 was the latest returned month. `python3 scripts/build.py` reproduces the CSVs offline from the archived JSON. The [build script](https://github.com/datasets/us-consumer-prices-by-category/blob/main/scripts/build.py) retains monthly observations and excludes annual averages.

For each category, the normalised index is `100 × current index / January 2000 index`; the percentage change subtracts 100. Changes since December 2019 use the same formula with that month's index as denominator. The original indexes have different base periods and their raw levels must not be compared across categories. Television data was rebased by BLS to December 2024 in May 2026; all history here comes from the same retrieved vintage, with no splice to older bases.

October 2025 is missing across the eight series. Hospital services also lacks October 2022 and August 2024. The monthly file contains explicit blank rows for these gaps. No interpolation or zero-filling is used. Source footnotes are retained.

## Updates

This is a frozen snapshot retrieved on 10 December 2026, covering January 2000 through October 2026. It is not automatically refreshed.

## Source and licence

Data: [U.S. Bureau of Labor Statistics, Consumer Price Index](https://www.bls.gov/cpi/), via its public API. The [BLS copyright policy](https://www.bls.gov/opub/copyright-information.htm) places its published material in the public domain, apart from previously copyrighted photographs and illustrations, and asks for source credit. These statistical data are labelled **US-PD**.

Definitions: [CPI series codes](https://www.bls.gov/cpi/factsheets/cpi-series-ids.htm), [rebased series](https://www.bls.gov/cpi/additional-resources/rebased-series.htm), [television quality adjustment](https://www.bls.gov/cpi/quality-adjustment/televisions.htm), [current adjustment methods](https://www.bls.gov/cpi/quality-adjustment/), [medical care](https://www.bls.gov/cpi/factsheets/medical-care.htm), and [college tuition](https://www.bls.gov/cpi/factsheets/college-tuition.htm).
