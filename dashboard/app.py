
import pandas as pd
import streamlit as st
import json
import urllib.request
import urllib.error


# --------------------------------------------------
# 1. Configure the dashboard webpage
# --------------------------------------------------

st.set_page_config(
    page_title="KernelGuard Dashboard",
    page_icon="🛡️",
    layout="wide"
)


# --------------------------------------------------
# 2. Display dashboard heading
# --------------------------------------------------

st.title("🛡️ KernelGuard Security Dashboard")

st.write("Runtime Process Monitoring and Risk Analysis")

st.divider()


# --------------------------------------------------
# 3. FastAPI endpoint
# --------------------------------------------------

API_URL = "http://127.0.0.1:8000/events"


# --------------------------------------------------
# 4. Function to fetch process events
# --------------------------------------------------

def fetch_events():
    """Fetch process events from the KernelGuard API."""

    try:
        with urllib.request.urlopen(API_URL, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))

        return data.get("events", [])

    except urllib.error.URLError:
        st.error(
            "Unable to connect to the KernelGuard API. "
            "Make sure the FastAPI server is running."
        )
        return []


# --------------------------------------------------
# 5. Retrieve events and convert into DataFrame
# --------------------------------------------------

events = fetch_events()

df = pd.DataFrame(events)


# --------------------------------------------------
# 6. Calculate security statistics
# --------------------------------------------------

total_events = len(df)

if not df.empty and "risk_level" in df.columns:

    low_risk = len(df[df["risk_level"] == "Low"])

    medium_risk = len(df[df["risk_level"] == "Medium"])

    high_risk = len(df[df["risk_level"] == "High"])

else:

    low_risk = 0
    medium_risk = 0
    high_risk = 0


# --------------------------------------------------
# 7. Display security overview
# --------------------------------------------------

st.subheader("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)

col2.metric("Low Risk", low_risk)

col3.metric("Medium Risk", medium_risk)

col4.metric("High Risk", high_risk)


# --------------------------------------------------
# 8. Display risk distribution chart
# --------------------------------------------------

st.divider()

st.subheader("Risk Distribution")

risk_data = pd.DataFrame(
    {
        "Number of Events": [
            low_risk,
            medium_risk,
            high_risk
        ]
    },
    index=["Low Risk", "Medium Risk", "High Risk"]
)

st.bar_chart(risk_data)


# --------------------------------------------------
# 9. Process risk filter
# --------------------------------------------------

st.divider()

st.subheader("Filter Process Events")

selected_risk = st.selectbox(
    "Select Risk Level",
    ["All", "Low", "Medium", "High"]
)

if df.empty or "risk_level" not in df.columns:

    filtered_df = df

elif selected_risk == "All":

    filtered_df = df

else:

    filtered_df = df[df["risk_level"] == selected_risk]


# --------------------------------------------------
# 10. Display detected process events
# --------------------------------------------------

st.divider()

st.subheader("Detected Process Events")

if not filtered_df.empty:

    display_columns = [
        "id",
        "pid",
        "process_name",
        "executable_path",
        "event_type",
        "risk_score",
        "risk_level"
    ]

    available_columns = [
        column for column in display_columns
        if column in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[available_columns],
        width="stretch",
        hide_index=True
    )

else:

    st.info(
        "No process events found for the selected risk level."
    )


# --------------------------------------------------
# 11. Refresh dashboard
# --------------------------------------------------

st.divider()

if st.button("Refresh Dashboard"):

    st.rerun()


