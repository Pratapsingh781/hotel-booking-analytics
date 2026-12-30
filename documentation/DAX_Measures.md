# Recommended DAX metric definitions

The following are **recommended definitions and display names** based on the verified CSV arithmetic, not an export of the existing model's internal expressions. Keep the original column names to preserve the PBIX schema. Apply or compare these in Power BI Desktop before saving and refreshing the report.

```dax
Total Bookings = COUNTROWS(hotel_bookings)

Cancelled Bookings =
    CALCULATE([Total Bookings], KEEPFILTERS(hotel_bookings[booking_status] = "Canceled"))

No-Show Bookings =
    CALCULATE([Total Bookings], KEEPFILTERS(hotel_bookings[booking_status] = "No-Show"))

Completed Bookings =
    CALCULATE([Total Bookings], KEEPFILTERS(hotel_bookings[booking_status] = "Completed"))

Cancellation Rate = DIVIDE([Cancelled Bookings], [Total Bookings])

No-Show Rate = DIVIDE([No-Show Bookings], [Total Bookings])

Cancellation or No-Show Rate =
    DIVIDE([Cancelled Bookings] + [No-Show Bookings], [Total Bookings])

Estimated Gross Booking Value = SUM(hotel_bookings[gross_booking_value])

Estimated Completed Booking Value = SUM(hotel_bookings[realized_revenue])

Estimated Unrealized Booking Value = SUM(hotel_bookings[revenue_at_risk])

Booked Nights = SUM(hotel_bookings[booked_nights])

Completed Booking Nights =
    CALCULATE([Booked Nights], KEEPFILTERS(hotel_bookings[booking_status] = "Completed"))

Weighted Completed ADR =
    DIVIDE([Estimated Completed Booking Value], [Completed Booking Nights])

Booked Guest Instances = SUM(hotel_bookings[booked_guests])

Repeat Booking Rate =
    DIVIDE(
        CALCULATE([Total Bookings], KEEPFILTERS(hotel_bookings[is_repeated_guest] = 1)),
        [Total Bookings]
    )

Average Booked Stay = DIVIDE([Booked Nights], [Total Bookings])

Average Lead Time = AVERAGE(hotel_bookings[lead_time])
```

Format rates as percentages and currency using the dataset/report assumption. ADR is weighted by completed booking nights; zero-ADR completed nights remain in the denominator. Booking value is an estimate, not a revenue recognition measure. Status metrics reconcile to all included records.
