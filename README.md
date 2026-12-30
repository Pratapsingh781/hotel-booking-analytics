# Hotel Booking Demand Analytics | Power BI

**Pratap Singh — Data Analytics Portfolio** · [GitHub](https://github.com/Pratapsingh781) · [LinkedIn](https://www.linkedin.com/in/pratap-singh-8b6273291/)

A three-page Power BI report exploring booking demand, cancellation patterns and guest composition for a city hotel and a resort hotel in a historical dataset (arrivals July 2015–August 2017). The analysis distinguishes estimated gross booking value from the portion associated with completed stays and canceled/no-show records.

## Dashboard preview

These screenshots and the original PBIX retain the existing emerald design and legacy metric labels. **“Realized Revenue” and “Revenue at Risk” refer to estimated completed and unrealized booking value, not verified receipts or losses.** See the [Power BI revision checklist](documentation/Power_BI_Revision.md) for the remaining Desktop-only presentation changes.

### 1. Overview
![Overview](screenshots/01-overview.png)

### 2. Cancellation analysis
![Cancellation analysis](screenshots/02-cancellation.png)

### 3. Guest and hotel performance
![Guest and hotel performance](screenshots/03-guest-hotel.png)

## Verified results — cleaned analytical scenario

| Metric | Result |
|---|---:|
| Original booking records | 119,390 |
| Analysed booking records | 86,637 |
| Completed | 62,652 (72.32%) |
| Canceled | 22,985 (26.53%) |
| No-show | 1,000 (1.15%) |
| Canceled or no-show | 23,985 (27.68%) |
| Estimated gross booking value | €34.45M |
| Estimated completed booking value | €22.97M (66.68%) |
| Estimated unrealized booking value | €11.48M (33.32%) |
| Booked nights | 316,506 |
| Completed booking nights | 220,260 (69.59%) |
| Weighted completed-stay ADR | €104.28 |
| Booked guest instances (not unique persons) | 175,931 |
| Bookings flagged as repeat guests | 3,144 (3.63%) |

Values use ADR × booked nights. EUR follows the existing report convention; financial receipts, refunds, fees, cancellation penalties and actual room inventory are not in the dataset.

## Business findings

- **Booking value:** 66.7% of estimated gross booked value is associated with completed reservations. The remaining €11.48M is associated with canceled/no-show records, not measured cash losses.
- **Hotel mix:** City Hotel has 53,042 bookings (61.22%) and a 28.81% cancellation rate versus Resort Hotel's 22.93%. City accounts for 66.48% of cancellations.
- **Demand pattern:** May 2017 is the highest arrival month (4,557 records); July 2017 is close behind (4,517). April–August 2017 recorded 4,129–4,557 bookings per month. The first and final calendar years are incomplete.
- **Market segment:** Online TA has 51,285 records (59.20%), a 34.53% cancellation rate and €9.29M of unrealized booking value. Direct and Offline TA/TO cancellation rates are 13.34% and 13.68%. Investigate channel mix and reconfirmation pilots rather than assuming a shift will cause savings.
- **Lead time:** Cancellation rate is 6.86% for 0–7 days and 40.82% for 366+ days. Bookings made at least 31 days ahead account for about 61% of records and 78% of cancellations; test a 30-day reconfirmation process.
- **Source markets:** Portugal contributes 26,863 records (31.01%) and 9,168 cancellations (34.13% rate), versus 23.12% elsewhere. Portugal has the largest cancellation count but not necessarily the highest rate.
- **Repeat-booking flag:** 6.87% cancellation on flagged repeat bookings versus 27.27% on other bookings. There is no unique customer identifier or acquisition-cost data; this cannot establish causation or incremental bookings.
- **Nights:** 96,246 booked nights are associated with canceled/no-show records, or 30.41% of booked nights. The corresponding shares are 33.60% at City and 26.83% at Resort. These are reservation nights, not an occupancy or room-capacity rate.

## Dataset and cleaning

Source: [Hotel Booking Demand on Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), based on Antonio, Almeida & Nunes (2019). Original data has 119,390 rows × 32 columns; clean data has 86,637 rows × 48 columns.

| Step | Removed | Remaining |
|---|---:|---:|
| Original | — | 119,390 |
| Exact duplicate occurrences | 31,994 | 87,396 |
| Zero booked nights | 651 | 86,745 |
| Zero booked guests | 106 | 86,639 |
| Negative ADR | 1 | 86,638 |
| ADR 5,400 outlier | 1 | 86,637 |

Exact duplicates are possible repeated extracts, **not confirmed duplicate reservations**: source data has no reliable booking ID. Removing exact rows substantially changes the sample, especially group records. The combined cancellation/no-show rate is 37.04% raw, 27.49% after exact-row deduplication, and 27.68% after all exclusions. Use original data as a sensitivity comparison; do not generalize the cleaned scenario to all reservations.

The existing clean dataset retains 1,052 zero-ADR rows; zero-priced completed nights are included in the weighted ADR. Missing country and agent values become explicit labels, children missing values become zero, and legacy categories are standardized. Booking date is derived from arrival date minus lead time. Seven near-identical transformed rows are preserved.

Further details: [Deduplication decision](documentation/Deduplication_Decision.md) · [Data dictionary](documentation/Data_Dictionary.md).

## Reproduce and validate

The reproducible Python pipeline uses the committed original CSV and a country-label lookup reconstructed from the original cleaned dataset. It preserves the existing Power BI schema.

```bash
python -m pip install -r requirements.txt
python scripts/prepare_data.py
python scripts/validate_data.py
```

The first command creates a separate rebuilt CSV without replacing the committed clean file. The validation script independently rebuilds and compares all 86,637 × 48 values and checks the status split, booking value totals, nights and guest counts. The validation passed on the supplied files.

## Data model and Power BI use

The existing report contains a booking fact table, Calendar date dimension and dedicated measures table. See [DAX measure definitions](documentation/DAX_Measures.md) for metric logic and corrected display-name recommendations.

1. Download [Hotel Booking Analysis.pbix](Hotel%20Booking%20Analysis.pbix) and [hotel_bookings_clean.csv](hotel_bookings_clean.csv).
2. Open the PBIX in Power BI Desktop. If the local CSV path is unavailable, use Transform Data → Data source settings to select the downloaded clean CSV, then refresh.
3. Use Year, Hotel Type and Country slicers on the report pages. The bottom commentary describes the unfiltered historical sample; it is not dynamic.
4. The original report file and its screenshots are preserved. Interactive refresh, slicer synchronization and the display-label changes in the revision checklist require Power BI Desktop validation.

## Repository map

- `Hotel Booking Analysis.pbix` — original three-page Power BI report
- `hotel_bookings_raw.csv` — unchanged original dataset
- `hotel_bookings_clean.csv` — existing analytical scenario
- `scripts/` — reproducible preparation and validation
- `data/country_lookup.csv` — original cleaned country-label mapping
- `documentation/` — methodology, data dictionary, measures and revision checklist
- `screenshots/` — original dashboard page previews

## Limitations and next steps

Historical, descriptive analysis only. No verified booking or customer identifiers, live forecast, receipts, real occupancy or causal inference. The dataset may not generalize beyond the two hotels. Compare alternative deduplication scopes; validate the report in Desktop; investigate deposit type, earlier cancellations and booking-date cohorts before testing interventions. Follow the source dataset's redistribution terms.
