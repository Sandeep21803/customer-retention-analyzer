import pandas as pd
from datetime import datetime

df = pd.read_csv('data/customer_data.csv')
df['Last_Purchase_Date'] = pd.to_datetime(df['Last_Purchase_Date'])

today = datetime(2025, 3, 31)
df['Days_Since_Last_Purchase'] = (today - df['Last_Purchase_Date']).dt.days
df['Churned'] = df['Days_Since_Last_Purchase'].apply(lambda x: 1 if x > 90 else 0)

total_customers = len(df)
churned_customers = df['Churned'].sum()
active_customers = total_customers - churned_customers
churn_rate = round((churned_customers / total_customers) * 100, 2)
retention_rate = round(100 - churn_rate, 2)

summary = {
    'Total_Customers': total_customers,
    'Active_Customers': active_customers,
    'Churned_Customers': churned_customers,
    'Churn_Rate(%)': churn_rate,
    'Retention_Rate(%)': retention_rate
}

summary_df = pd.DataFrame([summary])
summary_df.to_csv('outputs/retention_metrics.csv', index=False)

segments = df.groupby('Gender')[['Churned']].mean().reset_index()
segments['Churn_Rate(%)'] = (segments['Churned'] * 100).round(2)
segments.to_csv('outputs/churn_summary.csv', index=False)

print('✅ Retention analysis complete!')
print(summary_df)
