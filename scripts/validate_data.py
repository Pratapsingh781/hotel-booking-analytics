"""Rebuild the historical portfolio scenario and verify the committed clean CSV."""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
from prepare_data import prepare, ROOT

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--raw',type=Path,default=ROOT/'hotel_bookings_raw.csv')
    ap.add_argument('--clean',type=Path,default=ROOT/'hotel_bookings_clean.csv')
    args=ap.parse_args()
    rebuilt,counts=prepare(args.raw)
    clean=pd.read_csv(args.clean)
    # Tolerance applies only to floating-point CSV serialization.
    pd.testing.assert_frame_equal(rebuilt,clean,check_dtype=False,rtol=0,atol=1e-8)
    assert [n for _,n in counts] == [119390,87396,86745,86639,86638,86637]
    assert clean.shape == (86637,48)
    assert clean.row_id.is_unique and not clean.isna().any().any()
    assert clean.booking_status.value_counts().to_dict() == {'Completed':62652,'Canceled':22985,'No-Show':1000}
    assert clean.is_canceled.eq(clean.booking_status.ne('Completed').astype(int)).all()
    assert clean.booked_nights.eq(clean.stays_in_weekend_nights+clean.stays_in_week_nights).all()
    assert clean.booked_guests.eq(clean.adults+clean.children+clean.babies).all()
    assert np.allclose(clean.gross_booking_value,clean.realized_revenue+clean.revenue_at_risk,rtol=0,atol=.005)
    assert round(clean.gross_booking_value.sum(),2)==34446254.93
    assert round(clean.realized_revenue.sum(),2)==22967611.95
    assert round(clean.revenue_at_risk.sum(),2)==11478642.98
    assert clean.booked_nights.sum()==316506
    assert clean.loc[clean.booking_status.eq('Completed'),'booked_nights'].sum()==220260
    assert clean.booked_guests.sum()==175931
    assert clean.is_repeated_guest.sum()==3144
    assert clean.is_zero_adr.sum()==1052
    print('PASS: all 86,637 × 48 data values match the rebuilt scenario; KPI checks passed.')
    for name,n in counts: print(f'{name}: {n:,}')

if __name__=='__main__':
    main()
