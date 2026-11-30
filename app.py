
# Team 3: Yanelvis Gomez, Aryana Furbush-Brewer, Chigozie Oge-Evans
# OPAN 3257 - Final Project Dashboard
# Track D: Last-Mile Delivery and Logistics

import streamlit as st
import pandas as pd
from pathlib import Path

# STEP 1: Configure the dashboard.
st.set_page_config(
    page_title="Team 3 - Delivery Operations",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Last-Mile Delivery Operations Dashboard")
st.write("OPAN 3257 | Team 3 | Track D")
st.write("Analyzing delivery failures, redelivery costs, and operational performance.")

# STEP 2: Load our exported dashboard metrics.
data_path = Path(__file__).parent / "data" / "metrics.csv"

if not data_path.exists():
    st.error("Dashboard data file was not found.")
    st.stop()

data = pd.read_csv(data_path)
data["value"] = pd.to_numeric(data["value"], errors="coerce")

# STEP 3: Separate the three metric types.
kpi = data[data["metric"] == "kpi"]
ranking = data[data["metric"] == "ranking"].copy()
trend = data[data["metric"] == "trend"].copy()

if kpi.empty or ranking.empty or trend.empty:
    st.error("One or more dashboard metrics are missing.")
    st.stop()

ranking = ranking.sort_values("value", ascending=False)
trend["date"] = pd.to_datetime(trend["label"])
trend = trend.sort_values("date")

failure_rate = float(kpi.iloc[0]["value"])
total_cost = ranking["value"].sum()

# STEP 4: Display headline KPIs.
st.header("Operational Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("First-Attempt Failure Rate", f"{failure_rate:.2f}%")

with col2:
    st.metric("Estimated Redelivery Labor Cost", f"${total_cost:,.2f}")

with col3:
    st.metric("Depots Analyzed", len(ranking))

# STEP 5: Interactive depot filter.
st.header("Depot Performance")

selected_depot = st.selectbox(
    "Select a depot to explore:",
    ["All depots"] + ranking["label"].tolist()
)

if selected_depot == "All depots":
    filtered_ranking = ranking
else:
    filtered_ranking = ranking[
        ranking["label"] == selected_depot
    ]

selected_cost = filtered_ranking["value"].sum()

st.metric(
    "Estimated Labor Cost - Selected Depot(s)",
    f"${selected_cost:,.2f}"
)

# STEP 6: Display the depot ranking chart.
st.subheader("Estimated Redelivery Labor Costs by Depot")

st.bar_chart(
    filtered_ranking,
    x="label",
    y="value",
    horizontal=True
)

st.caption(
    "Costs are estimates based on the team's labor assumptions, "
    "not directly recorded redelivery expenses."
)

# STEP 7: Display the network-wide trend chart.
st.header("Delivery Performance Over Time")

st.subheader("Daily First-Attempt Failure Rate")

st.line_chart(
    trend,
    x="date",
    y="value"
)

st.caption(
    "This trend represents the entire delivery network. "
    "The depot selector applies only to the cost ranking."
)

# STEP 8: Display actionable recommendations.
st.header("Actionable Recommendations")

st.markdown("""
**1. Reduce Access-Code Failures**

D05 and D03 recorded 43.3% of the network's access-code
failures. Launch a four-week pilot to verify customer access
instructions before dispatch.

**Target:** Reduce access-code failure rates by 20%.

---

**2. Lower Redelivery Labor Costs**

Alexandria Eisenhower and Tysons Fairfax Center had the highest
estimated redelivery labor costs. Improve scheduling by grouping
repeat stops within the same delivery areas.

**Target:** Reduce estimated redelivery costs by 10% without
increasing undelivered packages.

---

**3. Improve Route Efficiency**

Review route workloads and adjust scheduling at depots
experiencing consistently delayed route completion times.

**Target:** Reduce average verified route completion delays
by 15%.
""")

# STEP 9: Document limitations.
st.header("Data Limitations")

st.write(
    "This dashboard uses a synthetic March 2026 dataset. "
    "Redelivery costs are estimates rather than recorded expenses. "
    "Some routes have missing completion times, and valid April "
    "follow-up attempts are included in the underlying dataset. "
    "Redeliveries are associated with their packages' original routes."
)

st.caption(
    "Source: OPAN 3257 Track D synthetic last-mile delivery dataset, "
    "Georgetown University, Fall 2026."
)
