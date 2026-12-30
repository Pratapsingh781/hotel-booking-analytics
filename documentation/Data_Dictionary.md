# Data dictionary

The report grain is **one retained source record**; no real reservation or customer identifier is supplied. `row_id` is generated after sorting by arrival date and hotel.

| Field(s) | Meaning |
|---|---|
| hotel | City Hotel or Resort Hotel |
| is_canceled | Original flag: canceled OR no-show |
| reservation_status, reservation_status_date | Source final status and status date |
| booking_status | Completed (Check-Out), Canceled, No-Show |
| lead_time | Days between booking and arrival |
| arrival_date_year/month/week_number/day_of_month, arrival_month_num, arrival_date, year_month | Arrival date attributes and derived calendar fields |
| booking_date | Derived arrival date minus lead time |
| stays_in_weekend_nights, stays_in_week_nights, booked_nights | Reserved nights; total is sum of weekend and weekday |
| adults, children, babies, booked_guests | Party counts; sum is guest instances per record; missing children set to zero |
| country_code, country | Original code and mapped label, unknown explicitly tagged |
| meal | Standardized meal package; source Undefined retained under legacy Self Catering mapping |
| market_segment, distribution_channel, customer_type, deposit_type | Booking descriptors; unknown and group labels standardized |
| agent | Source pseudonymous agent code; missing labelled No Agent |
| is_repeated_guest, guest_type | Source repeat flag and derived booking category, not unique person counts |
| previous_cancellations, previous_bookings_not_canceled | Source counts of prior bookings |
| reserved_room_type, assigned_room_type | Source room type codes |
| booking_changes, days_in_waiting_list | Source booking change and waiting-day counts |
| adr | Average daily rate as supplied; EUR report convention |
| required_car_parking_spaces, total_of_special_requests | Source counts |
| gross_booking_value | ADR × booked nights (estimate) |
| realized_revenue | Legacy column: estimated booking value for completed records, zero otherwise |
| revenue_at_risk | Legacy column: estimated booking value for canceled/no-show records, zero otherwise |
| lead_time_bucket, lead_time_bucket_order | 0–7, 8–30, 31–90, 91–180, 181–365, >365 days; display order 1–6 |
| has_children_or_babies | Derived party-composition label |
| is_zero_adr | 1 when ADR is zero |

The source company field was dropped after exact-row deduplication. The project preserves the original CSV for lineage. Actual cash receipts, cancellation penalties, room availability, true occupancy, customer acquisition costs and unique IDs are unavailable.
