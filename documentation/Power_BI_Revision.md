# Power BI Desktop revision checklist

The CSV data, row-level calculations and project documentation have been validated outside Desktop. The existing PBIX and screenshots are preserved to avoid damaging the binary model. The following changes remain to be applied and verified in Power BI Desktop.

## Preserve the design

Keep the emerald palette, sidebar navigation, three-page layout and 1920 × 1080 canvas. Rename display labels on cards and chart titles rather than removing data model columns.

| Existing label | Recommended label |
|---|---|
| Realized Revenue | Est. Completed Booking Value |
| Revenue at Risk | Est. Unrealized Booking Value |
| Average ADR | Weighted Completed ADR |
| Total Night Stay by Hotel Type | Booked Nights by Hotel |
| Booked Guests | Booked Guest Instances |
| Realized Nights | Completed Booking Nights |

Replace each page's static heading with **Full-dataset insights (not slicer-responsive)** and use concise, validated copy:

**Overview:** Completed bookings account for 66.7% of estimated booking value. City has 61.2% of records and a 28.81% cancellation rate vs 22.93% at Resort. May 2017 had the most arrival records (4,557).

**Cancellation:** Online TA contributes 77% of cancellations (34.53% cancellation rate). Direct and Offline TA/TO rates are 13.34% and 13.68%. Longer lead times are associated with higher cancellation; test a reconfirmation pilot.

**Guest & hotel:** Portugal contributes 31% of records and the most cancellations by count. Repeat-flagged bookings cancel at 6.87% vs 27.27% otherwise; there is no causal inference. Canceled/no-show nights make up 33.60% of City and 26.83% of Resort booked nights.

Keep any gross-versus-completed visual clearly labelled as estimated booking value. Show the combined cancellation/no-show rate separately from cancellation-only.

## Desktop verification before re-exporting screenshots

- Refresh using the repository's root clean CSV; check relationship from Calendar to arrival date.
- Verify 86,637 booking records, 22,985 canceled, 1,000 no-shows and weighted completed ADR €104.28.
- Verify each page's Year/Hotel/Country slicers and synchronize only if intended.
- Verify the market-segment chart's Unknown exclusion (2 records); document the filter.
- Verify month and lead-time bucket order, currency formatting and chart labels.
- Check visual text wrapping and interactions on all pages; save as a new PBIX and re-export screenshots.
