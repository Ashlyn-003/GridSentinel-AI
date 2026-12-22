
import os
import html
import pandas as pd
import streamlit as st

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="GridSentinel AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# THEME AND UI STYLING
# ============================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0B1220;
    color: #E8EEF7;
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0B1220 !important;
    color: #E8EEF7 !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111C2D !important;
    border-right: 1px solid #2B3B50;
}

[data-testid="stSidebar"] * {
    color: #E6EDF7 !important;
}

/* Headings */
h1, h2, h3, h4, h5 {
    color: #F4F7FC !important;
}

/* Normal text */
p, label, li {
    color: #C5D0DF;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #172438 !important;
    color: #F4F7FC !important;
    border: 1px solid #40536C !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder {
    color: #91A2B8 !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #172438 !important;
    color: #F4F7FC !important;
    border-color: #40536C !important;
}

[data-baseweb="select"] * {
    color: #F4F7FC !important;
}

/* Dropdown popovers */
[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="popover"] > div {
    background-color: #172438 !important;
    color: #F4F7FC !important;
    border: 1px solid #40536C !important;
}

[role="listbox"] {
    background-color: #172438 !important;
}

[role="option"] {
    background-color: #172438 !important;
    color: #F4F7FC !important;
}

[role="option"]:hover {
    background-color: #25445A !important;
    color: #FFFFFF !important;
}

/* Multiselect tags */
[data-testid="stMultiSelect"] span {
    color: #F4F7FC !important;
}

/* Calendar popups */
[data-baseweb="calendar"] {
    background-color: #172438 !important;
    color: #F4F7FC !important;
}

[data-baseweb="calendar"] * {
    color: #F4F7FC !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #152236;
    border: 1px solid #30435B;
    border-radius: 12px;
    padding: 17px;
}

[data-testid="stMetricLabel"] {
    color: #AFC0D4 !important;
}

[data-testid="stMetricValue"] {
    color: #F4F7FC !important;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #142135 !important;
    border: 1px solid #344A63 !important;
    border-radius: 10px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #F1F5FA !important;
}

/* Data table */
[data-testid="stDataFrame"] {
    border: 1px solid #34465D;
    border-radius: 9px;
}

/* Buttons */
.stButton button {
    background-color: #155B59 !important;
    color: #FFFFFF !important;
    border: 1px solid #38B8A6 !important;
    border-radius: 8px !important;
}

.stButton button:hover {
    background-color: #20766D !important;
    color: #FFFFFF !important;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #B9C7D8 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #53DCC5 !important;
}

/* Remove default white alert backgrounds */
[data-testid="stAlert"] {
    background-color: #172438 !important;
    color: #F4F7FC !important;
    border: 1px solid #40536C !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #F4F7FC !important;
}

/* Dividers */
hr {
    border-color: #2C4058 !important;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# REUSABLE CUSTOM DARK MESSAGE BOX
# ============================================================

def dark_message(title, message, accent="#38B8A6"):
    safe_title = html.escape(str(title))
    safe_message = html.escape(str(message))

    st.markdown(
        f"""
        <div style="
            background-color:#172438;
            color:#F4F7FC;
            border:1px solid #40536C;
            border-left:5px solid {accent};
            border-radius:10px;
            padding:18px 20px;
            margin:10px 0 20px 0;
            font-size:15px;
            line-height:1.7;
        ">
            <div style="
                color:{accent};
                font-size:12px;
                font-weight:700;
                letter-spacing:1.2px;
                margin-bottom:8px;
            ">
                {safe_title}
            </div>
            <div style="color:#F4F7FC;">
                {safe_message}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div style="
    background:linear-gradient(110deg,#132A3D,#123B43);
    padding:28px;
    border:1px solid #27616A;
    border-radius:15px;
    margin-bottom:25px;
">
    <div style="
        color:#53DCC5;
        font-size:13px;
        letter-spacing:2px;
        font-weight:600;
    ">
        3REX | PREDICTIVE MAINTENANCE PLATFORM
    </div>

    <h1 style="
        margin:8px 0;
        color:#FFFFFF !important;
        font-size:34px;
    ">
        ⚡ GridSentinel AI
    </h1>

    <p style="
        color:#C5D8E5 !important;
        margin:0;
        font-size:15px;
    ">
        Intelligent Distribution Asset Maintenance & Risk Prioritisation
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

RESULT_FILE = os.path.join(
    "data",
    "processed",
    "risk_rankings.csv"
)

if not os.path.exists(RESULT_FILE):
    dark_message(
        "RESULT FILE NOT FOUND",
        "Run the risk engine first: python -m src.risk_engine",
        "#E6A84A"
    )
    st.stop()

try:
    df = pd.read_csv(RESULT_FILE)
except Exception as error:
    dark_message(
        "DATA LOADING ERROR",
        str(error),
        "#E06C75"
    )
    st.stop()

if df.empty:
    dark_message(
        "NO DATA AVAILABLE",
        "The risk ranking file contains no candidate records.",
        "#E6A84A"
    )
    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

if "risk_score" in df.columns:
    df["risk_score"] = pd.to_numeric(
        df["risk_score"], errors="coerce"
    ).fillna(0)

if "rank" not in df.columns:
    df["rank"] = range(1, len(df) + 1)

if "priority_band" not in df.columns:
    df["priority_band"] = "REVIEW"

if "anomaly_status" not in df.columns:
    df["anomaly_status"] = "NOT AVAILABLE"

df["priority_band"] = (
    df["priority_band"].fillna("REVIEW").astype(str)
)

df["anomaly_status"] = (
    df["anomaly_status"].fillna("NOT AVAILABLE").astype(str)
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("## ⚙️ Control Panel")
st.sidebar.caption("Filter and inspect maintenance candidates")

priority_options = sorted(
    df["priority_band"].unique().tolist()
)

selected_priorities = st.sidebar.multiselect(
    "Maintenance Priority",
    options=priority_options,
    default=priority_options
)

anomaly_options = sorted(
    df["anomaly_status"].unique().tolist()
)

selected_anomalies = st.sidebar.multiselect(
    "ML Pattern Status",
    options=anomaly_options,
    default=anomaly_options
)

search_id = st.sidebar.text_input(
    "Search Maintenance ID",
    placeholder="Enter candidate ID"
)

filtered = df[
    df["priority_band"].isin(selected_priorities)
    & df["anomaly_status"].isin(selected_anomalies)
].copy()

if search_id.strip() and "dt_maint_id" in filtered.columns:
    filtered = filtered[
        filtered["dt_maint_id"].astype(str).str.contains(
            search_id.strip(),
            case=False,
            na=False
        )
    ]

st.sidebar.divider()

st.sidebar.markdown("### About GridSentinel")
st.sidebar.caption(
    "Decision-support prototype for maintenance prioritisation. "
    "Final maintenance decisions require human review."
)


# ============================================================
# KPI METRICS
# ============================================================

total_candidates = len(df)

high_priority = (
    df["priority_band"].str.upper() == "HIGH"
).sum()

unusual_patterns = (
    df["anomaly_status"].str.upper() == "UNUSUAL PATTERN"
).sum()

if "has_historical_match" in df.columns:
    historical_matches = (
        df["has_historical_match"].fillna(False).astype(bool).sum()
    )
else:
    historical_matches = 0

st.markdown("### System Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Candidates", f"{total_candidates:,}")
c2.metric("High Priority", f"{high_priority:,}")
c3.metric("Unusual Patterns", f"{unusual_patterns:,}")
c4.metric("Historical Matches", f"{historical_matches:,}")

st.divider()


# ============================================================
# CHARTS
# ============================================================

left, right = st.columns(2)

with left:
    st.markdown("### Maintenance Priority Distribution")

    priority_counts = (
        df["priority_band"]
        .value_counts()
        .reindex(["HIGH", "MEDIUM", "LOW", "REVIEW"])
        .dropna()
    )

    st.bar_chart(priority_counts)

with right:
    st.markdown("### ML Anomaly Pattern Distribution")

    anomaly_counts = df["anomaly_status"].value_counts()

    st.bar_chart(anomaly_counts)

st.divider()


# ============================================================
# CANDIDATE RANKING TABLE
# ============================================================

st.markdown("### Maintenance Candidate Ranking")

st.caption(
    f"Showing {len(filtered)} of {total_candidates} candidates"
)

preferred_columns = [
    "rank",
    "dt_maint_id",
    "risk_score",
    "priority_band",
    "anomaly_status",
    "breakdown_count",
    "corrective_count",
    "preventive_count",
    "days_since_maintenance"
]

visible_columns = [
    col for col in preferred_columns if col in filtered.columns
]

if visible_columns:
    st.dataframe(
        filtered[visible_columns],
        use_container_width=True,
        hide_index=True
    )
else:
    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# CANDIDATE INTELLIGENCE PROFILE
# ============================================================

st.divider()
st.markdown("### Candidate Intelligence Profile")

if "dt_maint_id" in filtered.columns and not filtered.empty:

    candidate_ids = (
        filtered["dt_maint_id"].astype(str).tolist()
    )

    selected_candidate = st.selectbox(
        "Select a maintenance candidate",
        options=candidate_ids
    )

    candidate = filtered[
        filtered["dt_maint_id"].astype(str)
        == selected_candidate
    ].iloc[0]

    st.markdown(
        f"""
        <div style="
            background:#142135;
            border:1px solid #344A63;
            border-radius:12px;
            padding:20px;
            margin-top:10px;
        ">
            <div style="
                color:#53DCC5;
                font-size:12px;
                letter-spacing:1px;
            ">
                SELECTED MAINTENANCE ENTITY
            </div>

            <h2 style="
                color:#FFFFFF !important;
                margin:8px 0;
            ">
                {html.escape(selected_candidate)}
            </h2>

            <p style="color:#B9C7D8 !important;">
                Priority: {html.escape(str(candidate.get("priority_band", "REVIEW")))}
                &nbsp; | &nbsp;
                Pattern: {html.escape(str(candidate.get("anomaly_status", "NOT AVAILABLE")))}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Risk Score",
        f'{candidate.get("risk_score", 0):.2f}'
    )

    m2.metric(
        "Breakdown Notifications",
        int(candidate.get("breakdown_count", 0))
    )

    m3.metric(
        "Corrective Notifications",
        int(candidate.get("corrective_count", 0))
    )

    if "preventive_count" in candidate.index:
        st.metric(
            "Preventive Notifications",
            int(candidate.get("preventive_count", 0))
        )

    # --------------------------------------------------------
    # EXPLANATION BOX - CUSTOM DARK PANEL
    # --------------------------------------------------------

    st.markdown("#### Explanation")

    explanation = candidate.get(
        "priority_explanation",
        "Review the historical maintenance indicators and anomaly status."
    )

    dark_message(
        "ANALYSIS",
        explanation,
        "#38B8A6"
    )

    # --------------------------------------------------------
    # RECOMMENDED ACTION - CUSTOM DARK PANEL
    # --------------------------------------------------------

    st.markdown("#### Recommended Action")

    recommendation = candidate.get(
        "recommendation",
        "Inspect maintenance history and arrange human review."
    )

    dark_message(
        "MAINTENANCE RECOMMENDATION",
        recommendation,
        "#E6A84A"
    )

else:
    dark_message(
        "NO CANDIDATE SELECTED",
        "No candidates match the selected filters. Change the filters to inspect a candidate.",
        "#E6A84A"
    )


# ============================================================
# METHODOLOGY
# ============================================================

st.divider()

with st.expander("How GridSentinel AI Works"):

    st.markdown("""
    **1. Historical data processing**

    Historical maintenance notifications are loaded and grouped
    by maintenance entity ID.

    **2. Risk scoring**

    A transparent heuristic score is calculated using breakdown,
    corrective and preventive maintenance history.

    **3. Anomaly detection**

    Isolation Forest identifies unusual patterns among the
    candidate records.

    **4. Priority ranking**

    Candidates are ranked and grouped into relative priority bands.

    **5. Maintenance decision support**

    The dashboard provides explanations and suggested actions
    for human review.
    """)

with st.expander("Model Methodology and Important Limitations"):

    st.markdown("""
    **Risk ranking:** The displayed score is a heuristic based on
    historical maintenance activity. It is not a calibrated
    probability of future transformer failure.

    **Anomaly detection:** Isolation Forest identifies unusual
    patterns within the candidate dataset. An anomaly flag does
    not confirm an actual fault or breakdown.

    **Data limitation:** The supplied maintenance entity IDs are
    not verified transformer IDs and cannot be reliably joined
    to the transformer master data.

    **Decision support:** GridSentinel AI is a prioritisation
    prototype. Field inspection and authorised human approval
    remain necessary before maintenance action.
    """)


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div style="
    text-align:center;
    color:#8093A9;
    font-size:12px;
    padding:25px 0 5px 0;
">
    GRID SENTINEL AI | 3REX | ODISHA ENERGY INNOVATION HACKATHON 2027
    <br>
    Human-supervised maintenance decision support
</div>
""", unsafe_allow_html=True)
