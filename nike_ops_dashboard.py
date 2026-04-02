import streamlit as st
import pandas as pd
from datetime import timedelta, datetime

st.set_page_config(page_title="Nike Canada | Retail Launch Ops", layout="wide")

st.title("Nike Canada: Retail Grand Opening Dashboard")
st.markdown("### Strategic Planning & Financial Operations Dashboard")

# Sidebar for Logic
st.sidebar.header("Operational Settings")
nike_season = st.sidebar.selectbox("Select Nike CODE Season", ["Spring", "Summer", "Fall", "Holiday"])
launch_date = st.sidebar.date_input("Target Opening Date", datetime(2026, 8, 15))

# Load Data
df = pd.read_csv('nike_opening_playbook.csv')

# --- LOGIC ENGINES ---
# 1. Date Logic
df['Deadline'] = df['days_from_launch'].apply(lambda x: launch_date + timedelta(days=x))
today = datetime.now().date()
df['Days_Left'] = df['Deadline'].apply(lambda x: (pd.to_datetime(x).date() - today).days)

# 2. Status Logic
def get_status(days):
    if days < 0: return "🔴 OVERDUE"
    if days <= 21: return "🟡 AT RISK"
    return "🟢 ON TRACK"
df['Status'] = df['Days_Left'].apply(get_status)

# 3. Financial Logic
df['Variance'] = df['planned_budget'] - df['actual_spend']
total_budget = df['planned_budget'].sum()
total_actual = df['actual_spend'].sum()
budget_utilization = (total_actual / total_budget)

# --- DASHBOARD VISUALS ---
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric("Target Date", launch_date.strftime("%b %d"))
with m2:
    st.metric("Days to Launch", (launch_date - today).days)
with m3:
    st.metric("Total Budget (CAD)", f"${total_budget:,.0f}")
with m4:
    st.metric("Budget Variance", f"${total_actual - total_budget:,.0f}", delta=f"{((total_actual/total_budget)-1)*100:.1f}%", delta_color="inverse")

st.progress(min(budget_utilization, 1.0), text=f"Budget Utilization: {budget_utilization:.1f}%")

st.divider()

# Interactive Data Table
st.subheader("📋 Milestone & Financial Tracker")
st.dataframe(df[['task_name', 'department', 'Deadline', 'Status', 'planned_budget', 'actual_spend', 'Variance']].sort_values('Deadline'), use_container_width=True)

# Executive Callouts
if total_actual > total_budget:
    st.warning(f"⚠️ **FINANCIAL ALERT:** Project is currently ${total_actual - total_budget:,.0f} over budget. Review 'PO Generation' (T-02) for cost overruns.")

st.info(f"**VP Insight:** Current budget utilization is at {budget_utilization*100:.1f}%. Capital is being deployed efficiently for the {nike_season} launch window.")