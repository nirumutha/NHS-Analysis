import pandas as pd
import plotly.express as px

# --- Part 1: Your Final, Corrected Data ---
data = {
    'Month': [
         'Jun 2024', 'Jul 2024', 'Aug 2024', 'Sep 2024',
         'Oct 2024', 'Nov 2024', 'Dec 2024', 'Jan 2025', 'Feb 2025',
         'Mar 2025', 'Apr 2025', 'May 2025'
    ],
    'Value': [
       1188546, 1474102, 1158332, 1269919,
        1976531, 1415504, 1238846, 1342971, 1213585,
        1274648, 1214250, 1204897
    ]
}

# --- Part 2: Create DataFrame and Plot ---
df_plot = pd.DataFrame(data)
print("✅ DataFrame created from your final data.")

total_missed_appts = df_plot['Value'].sum()
# CORRECTED: Title now reflects 13 months of data
chart_title = f"Monthly Missed Appointments: A Trend of Wasted Capacity ({total_missed_appts/1_000_000:.1f}M in 12 Months)"

# CHANGED: Create a bar chart instead of a line chart
fig = px.bar(
    df_plot,
    x='Month',
    y='Value',
    title=chart_title,
    labels={'Value': 'Number of Missed Appointments', 'Month': 'Month'},
    text='Value'  # ADDED: Use values as text labels
)

# Format the graph for clarity
fig.update_layout(
    title_font_size=22,
    plot_bgcolor='white',
    xaxis={'categoryorder':'array', 'categoryarray': data['Month']}
)

# CHANGED: Update traces for a bar chart
fig.update_traces(
    marker_color='#d9534f',
    texttemplate='%{text:.2s}',  # Format text on bars (e.g., 1.3M)
    textposition='outside'
)

# --- Part 3: Save the Final Plot ---
try:
    # CHANGED: Updated filename for the bar chart
    fig.write_image("wasted_appointments_bar_chart.png", width=1200, height=600, scale=2)
    print("✅ Final bar chart saved to 'wasted_appointments_bar_chart.png'")
except ValueError:
     print("❌ Error saving image. Please ensure 'kaleido' is installed: pip install kaleido")