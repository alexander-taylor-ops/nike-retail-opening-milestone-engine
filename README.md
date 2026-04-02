# Nike Canada: Retail Grand Opening Operational Engine & Automated Dashboard

## Project Overview
I developed this "Milestone Engine" to standardize the end-to-end execution of Nike Store Partner (NSP) openings in Canada. The tool replaces manual tracking with a logic-driven dependency tree, ensuring Finance, Legal, and Supply Chain are synchronized against a target launch date.

I developed this project based on the Nike role **'Lead - Branding and Operations'** that demands a hybrid approach of high-level strategy and "in-the-trenches" operational and project management execution.

## Project Structure

* `nike_ops_engine.py`: The backend logic and risk assessment script.
* `nike_opening_playbook.csv`: The master operational template and dependency tree.
* `nike_ops_dashboard.py`: The interactive Streamlit dashboard.

## Key Actionable Insights

* **Cross-Functional Synchronization:** Automated a 120-day "Critical Path" launch cycle, linking Legal trademark sign-offs to Supply Chain seasonal product forecasts.
* **Nike CODE Seasonal Alignment:** Integrated a "Seasonal CODE Checker" that validates launch dates against Nike’s internal "Creation to Operational Delivery Excellence" windows (Spring, Summer, Fall, Holiday).
* **Risk Mitigation & Dependency Logic:** Built an automated 'Status Engine' that flags downstream risks. For example, it identifies how a delay in Finance PO generation directly impacts the "At-Once" inventory ordering window.
* **Self-Service Business Intelligence (BI):** Built a dynamic Streamlit dashboard to serve as a real-time snapshot for Management. This allows leadership to perform "What-If" scenario planning and visualize project health instantly.
* **Agile Operational Excellence:** Designed the system to be a repeatable "Playbook" template, reducing manual administrative overhead and ensuring "Nike CODE" seasonal alignment.

* **Self-Service Business Intelligence (BI):**   Streamlit dashboard enables real-time "What-If" scenario planning, allowing leadership to visualize how shifts in upstream dependencies (e.g., Legal/Finance) impact downstream Supply Chain and Brand milestones, visualize project health and budget deployment at a glance.

![Dashboard Preview](dashboard_preview.png)

## Tech Stack
* **Python:** For dynamic date-shifting and dependency logic.

* **Pandas:** Data structuring and dependency mapping.
* **Streamlit:** Front-end BI dashboard for executive leadership.
* **Git/GitHub:** Version control and documentation.

