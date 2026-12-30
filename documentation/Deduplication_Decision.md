# Deduplication Decision & Impact Assessment

**Project:** Hotel Booking Demand Analytics | Power BI  
**Decision:** Retain the deduplicated analytical dataset, with an explicit limitation and raw-data sensitivity comparison.  
**Source files:** `hotel_bookings_raw.csv` (original), `hotel_bookings_clean.csv` (report-ready).

## 1. Issue and identification method

The original dataset contains 119,390 records and 32 columns. It does not contain a reliable source-system booking identifier. Exact duplicates were identified by comparing every original column, before dropping columns or creating derived fields. For each group of identical rows, the first occurrence was retained and subsequent occurrences were removed. Missing values in corresponding columns were treated as matching by pandas' duplicate detection. No fuzzy matching or partial-column deduplication was used.

| Measure | Result |
|---|---:|
| Original records | 119,390 |
| Exact duplicate occurrences removed | 31,994 (26.80%) |
| Records after deduplication only | 87,396 |
| Additional records removed by other cleaning rules | 759 |
| Final analytical records | 86,637 |

## 2. Decision and rationale

The project uses the deduplicated dataset to provide a consistent analytical scope and reduce potential overcounting if identical rows are repeated extracts of the same booking. This is an explicit analytical assumption, not a verified correction of source-system errors. The alternative of retaining all original records was considered; it avoids discarding potentially valid bookings but may retain repeated records. The deduplicated scope was selected for this portfolio version, with original data preserved and results compared against both scopes.

## 3. Risk and limitations

Because no genuine booking identifier is available, identical rows may represent separate valid reservations, including multiple rooms booked under identical group conditions. The generated `row_id` is a surrogate row identifier, not evidence of unique real-world bookings.

The removed records are not evenly distributed:

- 20,199 of 31,994 removed records (63.13%) have `is_canceled = 1`, compared with 37.04% in the original data.
- 14,869 of 19,811 original Groups market-segment records (75.05%) were removed, compared with 4,859 of 56,477 Online TA records (8.60%).
- The final dataset contains seven additional identical occurrences when `row_id` is excluded. No further deduplication is applied after transformations, because dropped or standardized fields can obscure original distinctions.

The removal may therefore underrepresent group demand and canceled/no-show bookings. The analysis does not establish whether those records were erroneous. Findings apply to the retained analytical records, not necessarily to the complete underlying hotel population.

## 4. Sensitivity analysis

The middle column isolates exact deduplication from the other cleaning steps. All figures were recomputed from the supplied CSVs.

| Metric | Original | Deduplication only | Final cleaned |
|---|---:|---:|---:|
| Booking records | 119,390 | 87,396 | 86,637 |
| Canceled and no-show records | 44,224 | 24,025 | 23,985 |
| Cancellation and no-show rate | 37.04% | 27.49% | 27.68% |
| Groups share of booking records | 16.59% | 5.65% | 5.65% |
| Groups cancellation and no-show rate | 61.06% | 27.01% | 27.21% |
| City Hotel share | 66.45% | 61.13% | 61.22% |
| Gross booking value (estimated, EUR) | €42,723,497.53 | €34,460,939.31 | €34,446,254.93 |

Deduplication alone reduces the combined cancellation/no-show rate by 9.55 percentage points. The final rate is 9.36 percentage points below the original rate after all cleaning steps. The final pure cancellation rate is 26.53% (22,985 records); the no-show rate is 1.15% (1,000 records). The combined rate uses `is_canceled`, which includes both statuses. Gross booking value is ADR multiplied by booked nights, not verified earned revenue; EUR follows the existing dashboard convention.

## 5. Additional cleaning exclusions

| Step (after deduplication) | Rows removed | Rows remaining |
|---|---:|---:|
| Zero booked nights | 651 | 86,745 |
| Zero booked guests | 106 | 86,639 |
| Negative ADR | 1 | 86,638 |
| ADR of 5,400 (outlier) | 1 | 86,637 |

The outlier and negative ADR exclusions are separate analytical decisions, not duplicate removals. Their validity cannot be confirmed from the CSV alone.

## 6. Reporting and mitigation

- Preserve the original CSV unchanged for audit and re-analysis.
- Use the final cleaned dataset consistently for all report KPIs, charts, and insights.
- Document this scope in the README or a methodology note; an additional dashboard page is not required.
- Present raw and cleaned results as distinct scopes, rather than mixing their totals.
- Revisit the decision if reliable source booking identifiers or booking-level transaction records become available.

## 7. Reproducibility

The following Python code reproduces the exact-duplicate identification step. The full reproducible pipeline is in [prepare_data.py](../scripts/prepare_data.py); [validate_data.py](../scripts/validate_data.py) rebuilds and compares every value against the committed cleaned CSV.

```python
import pandas as pd

df = pd.read_csv("hotel_bookings_raw.csv")
duplicate_mask = df.duplicated(keep="first")
duplicate_count = int(duplicate_mask.sum())
df_deduplicated = df.loc[~duplicate_mask].copy()

assert len(df) == 119390
assert duplicate_count == 31994
assert len(df_deduplicated) == 87396
```

## 8. Short disclosure for the dashboard or README

This report uses 86,637 cleaned booking records. Exact-row deduplication removed 31,994 of 119,390 original records (26.8%); other validation rules removed 759 more. Because the source lacks a unique booking ID, identical records may represent legitimate separate reservations. The original and final cancellation/no-show rates are 37.04% and 27.68%, respectively. Results should be interpreted within the cleaned analytical scope; the original data is retained for sensitivity analysis.
