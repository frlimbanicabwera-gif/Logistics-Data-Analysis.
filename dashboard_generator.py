import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the ALDI mock data
df = pd.read_csv('aldi_picking_data.csv')

# Convert Timestamp to datetime and extract the Hour for our trend chart
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Hour'] = df['Timestamp'].dt.hour

# 2. Calculate KPIs
total_volume = df['Quantity'].sum()
avg_accuracy = (1 - df['ErrorFlag'].mean()) * 100
active_headcount = df['PickerName'].nunique()

# 3. Set up the dashboard layout & ALDI Corporate Colors
plt.style.use('ggplot')
fig = plt.figure(figsize=(14, 10))
fig.suptitle('Logistics Performance & Efficiency Dashboard', fontsize=20, fontweight='bold', color='#00205B')

# --- Top Left: KPI Cards ---
ax_kpi = plt.subplot(2, 2, 1)
ax_kpi.axis('off')
kpi_text = (
    f"KEY PERFORMANCE INDICATORS\n\n"
    f"Total Volume: {total_volume:,} units\n\n"
    f"Avg Picking Accuracy: {avg_accuracy:.1f}%\n\n"
    f"Active Headcount: {active_headcount} pickers"
)
# Create a text box to act as our KPI cards
ax_kpi.text(0.1, 0.5, kpi_text, fontsize=16, va='center', ha='left',
            bbox=dict(facecolor='#f0f0f0', edgecolor='#00205B', boxstyle='round,pad=1'))

# --- Top Right: Volume by Zone (Slicer Data) ---
ax_zone = plt.subplot(2, 2, 2)
zone_volume = df.groupby('Zone')['Quantity'].sum().sort_values(ascending=True)
zone_volume.plot(kind='barh', ax=ax_zone, color='#FF8200') # ALDI Orange
ax_zone.set_title('Total Volume by Zone', fontsize=14, fontweight='bold', color='#00205B')
ax_zone.set_ylabel('')

# --- Bottom: Volume by Hour (Trend Chart) ---
ax_trend = plt.subplot(2, 1, 2)
hourly_volume = df.groupby('Hour')['Quantity'].sum().reset_index()

# Build the line and fill the area underneath it
sns.lineplot(data=hourly_volume, x='Hour', y='Quantity', marker='o', ax=ax_trend, color='#00A0DF', linewidth=2.5)
ax_trend.fill_between(hourly_volume['Hour'], hourly_volume['Quantity'], alpha=0.2, color='#00A0DF') # ALDI Light Blue

ax_trend.set_title('Volume by Hour (Trend & Peak Times)', fontsize=14, fontweight='bold', color='#00205B')
ax_trend.set_xlabel('Hour of Day (24H Format)')
ax_trend.set_ylabel('Total Quantity Picked')

# 4. Finalize and Save the dashboard image
plt.tight_layout()
plt.subplots_adjust(top=0.90)
plt.savefig('warehouse_dashboard.png', dpi=300)
print("Dashboard generated and saved successfully!")
