
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Paths
DATA_PATH = 'Ecommerce_Transactions_Data.csv'  # relative path
OUT_DIR = 'figures'
os.makedirs(OUT_DIR, exist_ok=True)

# Load & prep
df = pd.read_csv(DATA_PATH)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['TotalAmount'] = df['Price'] * df['Quantity']
is_cancel = df['TransactionNo'].astype(str).str.startswith('C')
clean = df[~is_cancel & (df['Quantity'] > 0)].copy()

# a) Distribution
plt.figure()
clean['TotalAmount'].plot(kind='hist', bins=50)
plt.title('Distribution of Transaction Amounts')
plt.xlabel('TotalAmount'); plt.ylabel('Count')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'a_distribution.png')); plt.close()

# a.1) Boxplot
plt.figure()
plt.boxplot(clean['TotalAmount'].dropna(), vert=True, showfliers=True)
plt.title('Transaction Amounts — Boxplot')
plt.ylabel('TotalAmount')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'a_boxplot.png')); plt.close()

# b) Monthly trend
monthly = clean.set_index('Date')['TotalAmount'].resample('MS').sum().dropna()
plt.figure()
monthly.plot()
plt.title('Monthly Revenue Trend')
plt.xlabel('Month'); plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'b_monthly_trend.png')); plt.close()

# b.1) Daily + 7D rolling
daily = clean.set_index('Date')['TotalAmount'].resample('D').sum().dropna()
roll7 = daily.rolling(7, min_periods=1).mean()
plt.figure()
daily.plot(label='Daily Revenue')
roll7.plot(label='7-Day Rolling Avg')
plt.title('Daily Revenue with 7-Day Rolling Average')
plt.xlabel('Date'); plt.ylabel('Revenue')
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'b_daily_rolling.png')); plt.close()

# b.2) Weekday pattern
wk = clean.copy()
wk['Weekday'] = wk['Date'].dt.day_name()
weekday_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
wk_rev = wk.groupby('Weekday')['TotalAmount'].sum().reindex(weekday_order)
plt.figure()
wk_rev.plot(kind='bar')
plt.title('Revenue by Weekday')
plt.xlabel('Weekday'); plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'b_weekday.png')); plt.close()

# c) Top categories
cat_rev = clean.groupby('Category')['TotalAmount'].sum().sort_values(ascending=False)
plt.figure()
cat_rev.head(10).plot(kind='bar')
plt.title('Top 10 Categories by Revenue')
plt.xlabel('Category'); plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'c_top_categories.png')); plt.close()

# c.1) Pareto chart (Top 20 categories)
from matplotlib import pyplot as plt
cum_pct = (cat_rev.cumsum() / cat_rev.sum() * 100)
fig, ax1 = plt.subplots()
cat_rev.head(20).plot(kind='bar', ax=ax1)
ax1.set_title('Pareto of Categories — Revenue & Cumulative % (Top 20)')
ax1.set_xlabel('Category'); ax1.set_ylabel('Revenue')
ax2 = ax1.twinx()
cum_pct.head(20).plot(ax=ax2)
ax2.set_ylabel('Cumulative %'); ax2.set_ylim(0, 100)
ax2.axhline(80, linestyle='--')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'c_pareto.png')); plt.close()

# d) RFM-lite scatter
cust_txn = clean.groupby('CustomerNo')['TransactionNo'].nunique()
cust_rev = clean.groupby('CustomerNo')['TotalAmount'].sum().sort_values(ascending=False)
cust_df = pd.DataFrame({'TxnCount': cust_txn}).join(cust_rev.rename('Revenue'))
cust_df['AvgOrderValue'] = cust_df['Revenue'] / cust_df['TxnCount']

plt.figure()
plt.scatter(cust_df['TxnCount'], cust_df['AvgOrderValue'], alpha=0.5)
plt.title('Customers: Frequency vs Avg Order Value')
plt.xlabel('Transactions per Customer (Frequency)')
plt.ylabel('Average Order Value')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, 'd_scatter_rfm.png')); plt.close()

print("Figures generated in ./figures")
