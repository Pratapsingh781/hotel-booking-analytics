"""Reproduce the portfolio's 86,637-row Hotel Booking cleaning scenario.

Usage: python scripts/prepare_data.py --raw hotel_bookings_raw.csv --output hotel_bookings_rebuilt.csv
Compare the rebuilt dataset with the committed clean CSV using validate_data.py.
Identical source records are *suspected* duplicates, not confirmed bookings.
"""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
def prepare(raw_path):
    raw = pd.read_csv(raw_path)
    df = raw.drop_duplicates().copy()
    counts = [('raw',len(raw)), ('exact duplicate occurrences excluded',len(df))]
    df['children'] = df['children'].fillna(0).astype(int)
    df['booked_nights'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
    df['booked_guests'] = df['adults'] + df['children'] + df['babies']
    for name, mask in [
        ('positive booked nights', df.booked_nights.gt(0)),
        ('positive booked guests', df.booked_guests.gt(0)),
        ('nonnegative ADR', df.adr.ge(0)),
        ('exclude ADR=5400 outlier', df.adr.ne(5400)),
    ]:
        df = df.loc[mask.reindex(df.index)].copy()
        counts.append((name,len(df)))
    df['country_code'] = df.country.fillna('UNK')
    country = pd.read_csv(ROOT/'data/country_lookup.csv').set_index('country_code')['country']
    df['country'] = df.country_code.map(country).fillna(df.country_code)
    df['meal'] = df.meal.map({'BB':'Bed & Breakfast','HB':'Half Board','FB':'Full Board','SC':'Self Catering','Undefined':'Self Catering'})
    df['market_segment'] = df.market_segment.replace({'Groups':'Groups (segment)','Undefined':'Unknown'})
    df['distribution_channel'] = df.distribution_channel.replace({'Undefined':'Unknown'})
    df['customer_type'] = df.customer_type.replace({'Group':'Group (customer)'})
    df['agent'] = df.agent.apply(lambda x: 'No Agent' if pd.isna(x) else f'Agent {int(x)}')
    df = df.drop(columns='company')
    df['arrival_date'] = pd.to_datetime(df.arrival_date_month.str[:3]+' '+df.arrival_date_day_of_month.astype(str)+' '+df.arrival_date_year.astype(str),format='%b %d %Y')
    df['arrival_month_num'] = df.arrival_date.dt.month
    df['booking_date'] = df.arrival_date - pd.to_timedelta(df.lead_time,unit='D')
    df['year_month'] = df.arrival_date.dt.strftime('%Y-%m')
    df['booking_status'] = df.reservation_status.map({'Check-Out':'Completed','Canceled':'Canceled','No-Show':'No-Show'})
    df['gross_booking_value'] = (df.adr * df.booked_nights).round(2)
    df['realized_revenue'] = df.gross_booking_value.where(df.booking_status.eq('Completed'),0)
    df['revenue_at_risk'] = df.gross_booking_value.where(df.booking_status.ne('Completed'),0)
    df['guest_type'] = np.where(df.is_repeated_guest.eq(1),'Repeat Guest','New Guest')
    labels = ['0-7 days','8-30 days','31-90 days','91-180 days','181-365 days','365+ days']
    df['lead_time_bucket'] = pd.cut(df.lead_time,[-1,7,30,90,180,365,np.inf],labels=labels).astype(str)
    df['lead_time_bucket_order'] = df.lead_time_bucket.map(dict(zip(labels,range(1,7))))
    df['has_children_or_babies'] = np.where(df.children+df.babies>0,'With Children or Babies','No Children or Babies')
    df['is_zero_adr'] = df.adr.eq(0).astype(int)
    df = df.sort_values(['arrival_date','hotel'],kind='stable').reset_index(drop=True)
    df.insert(0,'row_id',np.arange(1,len(df)+1))
    for name in ['arrival_date','booking_date']:
        df[name] = df[name].dt.strftime('%Y-%m-%d')
    cols = ['row_id'] + [x for x in raw.columns if x != 'company'] + ['country_code','arrival_month_num','arrival_date','booking_date','booked_nights','booked_guests','gross_booking_value','realized_revenue','revenue_at_risk','year_month','booking_status','guest_type','lead_time_bucket','has_children_or_babies','is_zero_adr','lead_time_bucket_order']
    return df[cols], counts

if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--raw',type=Path,default=ROOT/'hotel_bookings_raw.csv')
    ap.add_argument('--output',type=Path,default=ROOT/'hotel_bookings_rebuilt.csv')
    args=ap.parse_args()
    if args.output.resolve() == args.raw.resolve():
        ap.error('Output must differ from raw input.')
    df,counts=prepare(args.raw)
    for name,count in counts: print(f'{name}: {count:,}')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(args.output,index=False)
    print(f'Saved {len(df):,} rows × {len(df.columns)} columns to {args.output}')
