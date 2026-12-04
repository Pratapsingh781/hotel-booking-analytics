# Hotel Booking Demand Analytics — Power BI

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Measures-1F6FEB)
![Rows](https://img.shields.io/badge/Bookings-86%2C637-22E191)
![Status](https://img.shields.io/badge/Status-Portfolio--Ready-22E191)

**Pratap Singh** — Aspiring Data Analyst · [GitHub](https://github.com/Pratapsingh781) · [LinkedIn](https://www.linkedin.com/in/pratap-singh-8b6273291/)

A three-page Power BI report that turns 119,390 raw hotel bookings into a de-duplicated,
revenue-aware view of demand, cancellations and guest behaviour for a City and a Resort hotel
(July 2015 – August 2017).

The core question is not "how many bookings did we get?" but **"how much of that revenue did we
actually keep?"** — which is why the model separates gross booking value from realized revenue
and revenue at risk.

---

## Dashboard preview

| Page | Preview |
|---|---|
| 1. Overview | ![Overview](screenshots/01-overview.png) |
| 2. Cancellation Analysis | ![Cancellation](screenshots/02-cancellation.png) |
| 3. Guest & Hotel Performance | ![Guest & Hotel](screenshots/03-guest-hotel.png) |

---

## Key numbers

| Metric | Value |
|---|---|
| Bookings analysed | **86,637** (from 119,390 raw) |
| Completed | 62,652 (72.3%) |
| Canceled | 22,985 (26.5%) |
| No-show | 1,000 (1.2%) |
| Gross booking value | **€34.45M** |
| Realized revenue | **€22.97M** (66.7%) |
| Revenue at risk | **€11.48M** (33.3%) |
| Booked nights | 316,506 |
| Realized nights | 220,260 (69.6%) |
| Realized ADR | **€104.28** |
| Guests | 175,931 |
| Repeat guests | 3,144 (3.63%) |

---

## Business questions answered

1. How much revenue is booked versus actually realized, and where does the gap sit?
2. Which hotel, market segment, channel, country and lead-time band drive cancellations?
3. Is demand growing, and when is the real peak season?
4. Who are the guests, where do they come from, and how loyal are they?
5. Where should commercial teams act first to protect revenue?

---

## Dataset

- **Source:** [Kaggle — Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
  (Antonio, Almeida & Nunes, 2019), City Hotel and Resort Hotel, arrivals July 2015 – August 2017.
- **Raw size:** 119,390 rows × 32 columns.
- **Analysed size:** 86,637 rows × 48 columns after cleaning and feature engineering.
- **Grain:** one row per booking.

---

## Data cleaning

The raw file contains a large number of exact duplicate rows, which materially inflate volume and
cancellation counts. De-duplication is therefore the single most important analytical decision in
this project.

| Step | Rows removed | Remaining |
|---|---:|---:|
| Raw file | — | 119,390 |
| Exact duplicates | 31,994 | 87,396 |
| Zero-night stays | 651 | 86,745 |
| Zero-guest bookings | 106 | 86,639 |
| Negative ADR | 1 | 86,638 |
| ADR outlier (€5,400) | 1 | **86,637** |

**Total removed: 32,753 rows (27.4%).**

Notes:

- 26.80% of all rows were exact duplicates; 63.13% of the removed rows were canceled or no-show,
  which is why the headline cancellation rate falls from **37.0% (raw)** to **27.7% (cleaned)**.
  Group bookings were the most affected segment (75.05% of rows removed).
- Seven near-duplicate rows remain because they differed only by the `company` column, which was
  dropped during cleaning. The effect on any KPI is below rounding.
- 1,052 zero-ADR rows are retained (complimentary stays / data-entry gaps). The reported ADR is
  revenue-weighted, so these rows do not distort it.

### Engineered fields

`booking_status` (Completed / Canceled / No-Show), `booked_nights`, `booked_guests`,
`gross_booking_value`, `realized_revenue`, `revenue_at_risk`, `lead_time_bucket`,
`has_children_or_babies`, `is_zero_adr`, `country_code`, `year_month`.

The full rationale, alternatives considered and raw-vs-cleaned sensitivity analysis are documented
in **[Deduplication_Decision.md](documentation/Deduplication_Decision.md)**.

---

## Data model

A compact model built for filter-friendly analysis:

- **`hotel_bookings`** — the cleaned fact table (86,637 rows).
- **`Calendar`** — date dimension with `Year` and `Year Month`, driving the slicers and trends.
- **`measure`** — a dedicated measures table (keeps all DAX in one place).

---

## Core measures (logic)

```dax
Total Bookings       = COUNTROWS ( hotel_bookings )

Cancelled Bookings   =
CALCULATE ( COUNTROWS ( hotel_bookings ), hotel_bookings[booking_status] = "Canceled" )

Cancellation Rate    = DIVIDE ( [Cancelled Bookings], [Total Bookings] )

No-Show Rate         =
DIVIDE (
    CALCULATE ( COUNTROWS ( hotel_bookings ), hotel_bookings[booking_status] = "No-Show" ),
    [Total Bookings]
)

Gross Booking Value  = SUM ( hotel_bookings[gross_booking_value] )
Realized Revenue     = SUM ( hotel_bookings[realized_revenue] )
Revenue at Risk      = SUM ( hotel_bookings[revenue_at_risk] )

Realized Nights      =
CALCULATE ( SUM ( hotel_bookings[booked_nights] ), hotel_bookings[booking_status] = "Completed" )

Realized ADR         = DIVIDE ( [Realized Revenue], [Realized Nights] )
```

**Definition note:** the cancellation rate is cancelled bookings ÷ all bookings, so no-shows stay
in the denominator but are reported separately (1.15%). Revenue at risk includes no-shows.

---

## Report structure

### Page 1 — Overview

Five KPIs (bookings, guests, realized revenue, cancellation rate, realized ADR), a monthly booking
trend, hotel mix and realized revenue by hotel.

- Only **67%** of booked value is realized: €34.4M booked, €23.0M collected, €11.5M at risk.
- City carries **61%** of bookings but only **53%** of realized revenue, and **66%** of all
  cancellations (28.8% cancellation vs 22.9% at Resort).
- Demand grew from 1.7K bookings/month (Jul 2015) to a **~4.6K/month plateau in spring 2017**;
  the high season runs April–August, not a single peak month.

### Page 2 — Cancellation Analysis

Cancellation KPIs, a 26-month cancellation-rate trend, and cancellation rates by hotel, market
segment and lead time.

- **Online TA is the leak:** 59% of bookings and 34.5% cancellation — 77% of all cancellations and
  €9.3M of the €11.5M at risk.
- **Direct (13.3%) and Offline TA/TO (11.7%)** are the stable core, at roughly a third of the
  Online TA rate.
- **Lead time predicts cancellation:** 6.8% at 0–7 days rising to 40.8% at 365+ days. Bookings made
  31+ days ahead are 61% of volume but 78% of cancellations — the case for a T-30 re-confirmation.

### Page 3 — Guest & Hotel Performance

Guest KPIs, top-10 source markets, guest composition, stay-night mix, nights and ADR by hotel.

- **Portugal is 31.0% of bookings (26.9K)** and cancels at 34.1% vs 23.1% elsewhere; GBR, FRA and
  DEU cancel at only 19–20%.
- **Retention is untouched:** 3.6% repeat guests, who cancel at 6.9% vs 27.3% for new guests.
  A +2pp repeat share would add ≈1.7K bookings with no acquisition spend.
- **30% of booked nights never happen** (96K of 317K), and City loses 32% of nights vs 26% at
  Resort — capacity should be planned on realized nights.

---

## Validation

| Check | Result |
|---|---|
| Status split reconciles | 62,652 + 22,985 + 1,000 = 86,637 |
| Revenue reconciles | €22,967,612 + €11,478,643 = €34,446,255 |
| Realized ADR | €22,967,612 ÷ 220,260 = €104.28 |
| Cancellation rate | 22,985 ÷ 86,637 = 26.53% |
| No-show rate | 1,000 ÷ 86,637 = 1.15% |
| Repeat rate | 3,144 ÷ 86,637 = 3.63% |
| Realized night share | 220,260 ÷ 316,506 = 69.6% |

---

## Limitations & assumptions

- **De-duplication** assumes exact duplicate rows are data artefacts, not genuine repeat bookings.
  This is disclosed rather than hidden; the raw-vs-cleaned sensitivity is shown above.
- **No-shows** are excluded from the cancellation rate and reported separately.
- **Zero-ADR rows** are retained; ADR is revenue-weighted.
- **Arrival date** is the time axis; booking date is available but not used for the trend.
- **2015 is partial** (July–December) and the dataset ends in August 2017, so year-on-year
  comparisons are limited.
- Historical data only — the report describes, it does not forecast.

---

## Repository structure

```
Hotel-Booking-Demand-Analytics/
├── Hotel_Booking_Analysis.pbix
├── README.md
├── data/
│   ├── hotel_bookings_raw.csv
│   └── hotel_bookings_clean.csv
├── screenshots/
│   ├── 01-overview.png
│   ├── 02-cancellation.png
│   └── 03-guest-hotel.png
└── documentation/
    └── Deduplication_Decision.md
```

---

## How to use

1. Open `Hotel_Booking_Analysis.pbix` in Power BI Desktop.
2. If prompted, update the data source path to `data/hotel_bookings_clean.csv` and refresh.
3. Use the **Year**, **Hotel Type** and **Country** slicers to filter all three pages.
4. The report is designed at 1920 × 1080 (16:9) for full-screen presentation.

---

## What I would do next

- Add deposit type and previous-cancellation history — the two strongest cancellation predictors
  in this dataset — to page 2.
- Build a booking-date cohort view to separate "demand fell" from "cancellations rose".
- Add a simple 3-month booking forecast and a target line to the trend.
- Publish to Power BI Service with row-level security by hotel.

---

## Author

**Pratap Singh**
Aspiring Data Analyst (fresher) — building end-to-end analytics projects in Power BI, SQL and Excel.

[GitHub](https://github.com/Pratapsingh781) · [LinkedIn](https://www.linkedin.com/in/pratap-singh-8b6273291/)

*Dataset source: [Kaggle — Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
(Antonio, Almeida & Nunes, 2019). Refer to the dataset page for licence terms.*
