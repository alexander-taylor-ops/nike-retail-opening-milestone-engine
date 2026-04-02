import pandas as pd
from datetime import timedelta, datetime

# I am setting the 'Target Launch Date' for a new Nike Store Partner (NSP) in Toronto
# In a real scenario, this would be the input from the Director or Planning team
target_date_str = "2026-08-15"
target_date = datetime.strptime(target_date_str, "%Y-%m-%d")

# I am loading the data which contains the cross-functional milestones
playbook = pd.read_csv('nike_opening_playbook.csv')

# I am calculating the 'Deadline' for each task based on the days_from_launch logic
# This ensures that all departments (Finance, Legal, Sports Marketing) are aligned
playbook['deadline'] = playbook['days_from_launch'].apply(lambda x: target_date + timedelta(days=x))

# I am adding a 'Status' check to identify 'At Risk' milestones 
# (e.g., if a deadline is within the next 7 days and hasn't been flagged as 'Done')
today = datetime.now()
playbook['days_until_deadline'] = (playbook['deadline'] - today).dt.days

def check_urgency(days):
    if days < 0: return "❗ OVERDUE"
    if days <= 14: return "⚠️ CRITICAL PATH"
    return "✅ ON TRACK"

playbook['ops_status'] = playbook['days_until_deadline'].apply(check_urgency)

# I am sorting by the deadline to show the 'Critical Path' first
playbook = playbook.sort_values(by='deadline')

print(f"--- NIKE CANADA: RETAIL OPENING OPERATIONAL PLAN (Target: {target_date_str}) ---")
print(playbook[['task_name', 'department', 'deadline', 'ops_status']])

# I am exporting this for the cross-functional Weekly North America check-point
playbook.to_csv('nike_ops_launch_plan.csv', index=False)
# --- STEP 3: ADDING RISK MITIGATION LOGIC ---

# I am adding a 'Risk Factor' based on the days remaining
# If a task is 'CRITICAL' and has a dependency, I am flagging it for the Director
def assess_risk(row):
    if row['ops_status'] == "❗ OVERDUE":
        return f"HIGH: Blocks {row['department']} deliverables"
    if row['ops_status'] == "⚠️ CRITICAL PATH" and row['dependency_id'] != "None":
        return "MEDIUM: Potential Chain Delay"
    return "LOW"

playbook['risk_level'] = playbook.apply(assess_risk, axis=1)

# I am printing the final 'Executive Summary' for the Toronto Leadership team
print("\n--- NIKE CANADA: EXECUTIVE RISK SUMMARY ---")
print(playbook[['task_name', 'ops_status', 'risk_level']])