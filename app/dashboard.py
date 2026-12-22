
import os
import html
import pandas as pd
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="GridSentinel AI",
    page_icon="G",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# THEME AND CUSTOM CSS
# ============================================================

st.markdown("""
<style>
    :root {
        --bg: #0A111D;
        --panel: #111D2D;
        --panel2: #17263A;
        --border: #263B52;
        --text: #EAF1F8;
        --muted: #9BAEC2;
        --teal: #43D6C0;
        --blue: #58A6FF;
        --amber: #F2B65D;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: rgba(10,17,29,0.96);
    }

    [data-testid="stSidebar"] {
        background: #0E1928;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    h1, h2, h3, h4 {
        color: var(--text) !important;
        font-weight: 650 !important;
    }

    p, label, li, .stCaption {
        color: var(--muted);
    }

    [data-testid="stMetric"] {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 18px 20px;
        min-height: 112px;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted) !important;
    }

    [data-testid="stMetricValue"] {
        color: var(--text) !important;
    }

    [data-testid="stMetricDelta"] {
        color: var(--teal) !important;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background: #17263A !important;
        border-color: #344A63 !important;
        color: #FFFFFF !important;
    }

    div[data-baseweb="select"] *,
    div[data-baseweb="input"] input {
        color: #FFFFFF !important;
    }

    div[data-baseweb="popover"] {
        background: #17263A !important;
    }

    div[data-baseweb="menu"] {
        background: #17263A !important;
    }

    div[data-baseweb="menu"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stExpander"] {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 12px;
    }

    [data-testid="stTabs"] button {
        color: var(--muted);
    }

    [data-testid="stTabs"] button[aria-selected="true"] {
        color: var(--teal) !important;
        border-bottom-color: var(--teal) !important;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        max-width: 1500px;
    }

    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem;
    }

    .hero {
        background: linear-gradient(115deg, #142B40 0%, #123A43 100%);
        border: 1px solid #285365;
        border-radius: 18px;
        padding: 28px 32px;
        margin-bottom: 25px;
    }

    .hero-tag {
        color: #70E5D2;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 10px;
    }

    .hero-title {
        color: #FFFFFF;
        font-size: 34px;
        font-weight: 750;
        letter-spacing: -0.8px;
        margin: 0;
    }

    .hero-subtitle {
        color: #C0D3E2;
        font-size: 14px;
        margin-top: 9px;
    }

    .section-label {
        color: #65DCCB;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 1.5px;
        margin-bottom: 7px;
    }

    .panel {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .info-panel {
        background: #142135;
        border: 1px solid #344A63;
        border-left: 4px solid var(--teal);
        border-radius: 12px;
        padding: 17px 20px;
        margin: 10px 0 18px 0;
    }

    .info-title {
        color: #FFFFFF;
        font-weight: 750;
        font-size: 13px;
        letter-spacing: 0.7px;
        margin-bottom: 8px;
    }

    .info-body {
        color: #D1DCE8;
        font-size: 14px;
        line-height: 1.65;
        overflow-wrap: anywhere;
    }

    .candidate-card {
        background: linear-gradient(120deg, #14263A, #172E40);
        border: 1px solid #34536B;
        border-radius: 15px;
        padding: 22px;
        margin: 12px 0 18px 0;
    }

    .candidate-id {
        color: #FFFFFF;
        font-size: 25px;
        font-weight: 750;
        margin: 7px 0;
        overflow-wrap: anywhere;
    }

    .candidate-meta {
        color: #B9CADD;
        font-size: 13px;
    }

    .nav-caption {
        color: #68DCCB;
        font-size: 10px;
        font-weight: 750;
        letter-spacing: 1.7px;
        margin-top: 12px;
        margin-bottom: 8px;
    }

    .footer {
        text-align: center;
        color: #74899F;
        font-size: 11px;
        padding: 30px 0 5px 0;
        border-top: 1px solid #1E3044;
        margin-top: 35px;
    }

    div.stButton > button {
        background: #1C7D78;
        color: white;
        border: 1px solid #299D92;
        border-radius: 9px;
        font-weight: 650;
    }

    div.stButton > button:hover {
        background: #239A8F;
        color: white;
        border-color: #43D6C0;
    }

    hr {
        border-color: #263B52 !important;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# REUSABLE DISPLAY FUNCTIONS
# ============================================================

def dark_message(title, message, accent="#43D6C0"):
    safe_title = html.escape(str(title))
    safe_message = html.escape(str(message))

    st.markdown(
        f"""
        <div class="info-panel" style="border-left-color:{accent};">
            <div class="info-title">{safe_title}</div>
            <div class="info-body">{safe_message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_heading(tag, heading, description=None):
    st.markdown(
        f'<div class="section-label">{html.escape(tag.upper())}</div>',
        unsafe_allow_html=True
    )
    st.markdown(f"### {heading}")

    if description:
        st.caption(description)


def safe_number(value, default=0):
    try:
        number = pd.to_numeric(value, errors="coerce")
        if pd.isna(number):
            return default
        return float(number)
    except (TypeError, ValueError):
        return default


def safe_count(value):
    return int(safe_number(value, 0))


def safe_bool(series):
    return (
        series.astype(str)
        .str.strip()
        .str.lower()
        .isin(["true", "1", "yes"])
    )


# ============================================================
# LOAD RESULTS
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
        "#F2B65D"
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
        "#F2B65D"
    )
    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

if "risk_score" in df.columns:
    df["risk_score"] = pd.to_numeric(
        df["risk_score"],
        errors="coerce"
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

for col in [
    "breakdown_count",
    "corrective_count",
    "preventive_count",
    "days_since_maintenance",
    "total_notifications",
    "anomaly_score"
]:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        ).fillna(0)

total_candidates = len(df)

high_priority = (
    df["priority_band"].str.upper() == "HIGH"
).sum()

medium_priority = (
    df["priority_band"].str.upper() == "MEDIUM"
).sum()

low_priority = (
    df["priority_band"].str.upper() == "LOW"
).sum()

unusual_patterns = (
    df["anomaly_status"].str.upper() == "UNUSUAL PATTERN"
).sum()

if "has_historical_match" in df.columns:
    historical_matches = safe_bool(
        df["has_historical_match"]
    ).sum()
else:
    historical_matches = 0


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown("""
<div style="padding:5px 0 15px 0;">
    <div style="
        color:#65DCCB;
        font-size:11px;
        font-weight:750;
        letter-spacing:2px;
    ">3REX TECHNOLOGY</div>

    <div style="
        color:#FFFFFF;
        font-size:22px;
        font-weight:800;
        margin-top:5px;
    ">GRIDSENTINEL</div>

    <div style="
        color:#91A9BF;
        font-size:11px;
    ">Intelligent Maintenance Platform</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(
    '<div class="nav-caption">NAVIGATION</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Workspace",
    [
        "Overview",
        "Candidate Explorer",
        "Maintenance Planner",
        "Methodology"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown(
    '<div class="nav-caption">CONTROL PANEL</div>',
    unsafe_allow_html=True
)

st.sidebar.caption(
    "Use these filters to inspect the candidate records."
)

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
    "Pattern Status",
    options=anomaly_options,
    default=anomaly_options
)

search_id = st.sidebar.text_input(
    "Search Maintenance ID",
    placeholder="Enter an ID..."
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

st.sidebar.markdown(
    "**Prototype status**"
)

st.sidebar.markdown(
    '<span style="color:#43D6C0;">●</span> '
    '<span style="color:#D1DCE8;">Analysis results loaded</span>',
    unsafe_allow_html=True
)

st.sidebar.caption(
    "Human-supervised maintenance decision support. "
    "Final maintenance decisions require authorised review."
)


# ============================================================
# MAIN HEADER
# ============================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">
        3REX &nbsp; | &nbsp; ODISHA ENERGY INNOVATION HACKATHON 2027
    </div>

    <div class="hero-title">
        GRIDSENTINEL AI
    </div>

    <div class="hero-subtitle">
        Intelligent Distribution Asset Maintenance
        &amp; Risk Prioritisation
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# PAGE 1: OVERVIEW
# ============================================================

if page == "Overview":

    section_heading(
        "Command Centre",
        "System Overview",
        "A consolidated view of maintenance candidate priorities "
        "and detected historical patterns."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Candidates",
        f"{total_candidates:,}"
    )

    c2.metric(
        "High Priority",
        f"{high_priority:,}"
    )

    c3.metric(
        "Unusual Patterns",
        f"{unusual_patterns:,}"
    )

    c4.metric(
        "Historical Matches",
        f"{historical_matches:,}"
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        section_heading(
            "Priority Intelligence",
            "Maintenance Priority Distribution"
        )

        priority_counts = (
            df["priority_band"]
            .value_counts()
            .reindex(["HIGH", "MEDIUM", "LOW", "REVIEW"])
            .dropna()
        )

        st.bar_chart(priority_counts)

    with right:
        section_heading(
            "Pattern Intelligence",
            "Anomaly Pattern Distribution"
        )

        anomaly_counts = df[
            "anomaly_status"
        ].value_counts()

        st.bar_chart(anomaly_counts)

    st.divider()

    section_heading(
        "Priority Snapshot",
        "Highest-ranked candidates",
        "The following records are ranked first by the current "
        "historical maintenance scoring method."
    )

    overview_columns = [
        "rank",
        "dt_maint_id",
        "risk_score",
        "priority_band",
        "anomaly_status"
    ]

    overview_columns = [
        col for col in overview_columns
        if col in df.columns
    ]

    st.dataframe(
        df.sort_values("rank")[overview_columns].head(10),
        use_container_width=True,
        hide_index=True
    )

    dark_message(
        "DECISION SUPPORT NOTICE",
        "Priority bands are relative rankings from historical "
        "maintenance indicators. They are not calibrated "
        "probabilities of future equipment failure.",
        "#43D6C0"
    )


# ============================================================
# PAGE 2: CANDIDATE EXPLORER
# ============================================================

elif page == "Candidate Explorer":

    section_heading(
        "Asset Intelligence",
        "Candidate Explorer",
        "Inspect maintenance entity records, historical indicators "
        "and individual ranking explanations."
    )

    st.caption(
        f"Showing {len(filtered):,} of {total_candidates:,} records"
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
        col for col in preferred_columns
        if col in filtered.columns
    ]

    if not filtered.empty:
        st.dataframe(
            filtered.sort_values("rank")[visible_columns],
            use_container_width=True,
            hide_index=True
        )
    else:
        dark_message(
            "NO MATCHING RECORDS",
            "Change the control panel filters to display candidates.",
            "#F2B65D"
        )

    st.divider()

    section_heading(
        "Individual Record",
        "Candidate Intelligence Profile",
        "Select a record to inspect its maintenance indicators."
    )

    if "dt_maint_id" in filtered.columns and not filtered.empty:

        candidate_ids = (
            filtered["dt_maint_id"]
            .astype(str)
            .tolist()
        )

        selected_candidate = st.selectbox(
            "Select a maintenance candidate",
            options=candidate_ids
        )

        candidate = filtered[
            filtered["dt_maint_id"].astype(str)
            == selected_candidate
        ].iloc[0]

        priority = html.escape(
            str(candidate.get("priority_band", "REVIEW"))
        )

        pattern = html.escape(
            str(candidate.get("anomaly_status", "NOT AVAILABLE"))
        )

        st.markdown(
            f"""
            <div class="candidate-card">
                <div class="section-label">
                    SELECTED MAINTENANCE ENTITY
                </div>
                <div class="candidate-id">
                    {html.escape(selected_candidate)}
                </div>
                <div class="candidate-meta">
                    Priority: {priority}
                    &nbsp;&nbsp; | &nbsp;&nbsp;
                    Pattern: {pattern}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Risk Score",
            f'{safe_number(candidate.get("risk_score", 0)):.2f}'
        )

        m2.metric(
            "Breakdown Notifications",
            safe_count(candidate.get("breakdown_count", 0))
        )

        m3.metric(
            "Corrective Notifications",
            safe_count(candidate.get("corrective_count", 0))
        )

        if "preventive_count" in candidate.index:
            st.metric(
                "Preventive Notifications",
                safe_count(candidate.get("preventive_count", 0))
            )

        st.markdown("#### Analysis Explanation")

        explanation = candidate.get(
            "priority_explanation",
            "Review the historical maintenance indicators and "
            "anomaly status."
        )

        dark_message(
            "ANALYSIS",
            explanation,
            "#43D6C0"
        )

        st.markdown("#### Recommended Action")

        recommendation = candidate.get(
            "recommendation",
            "Inspect maintenance history and arrange human review."
        )

        dark_message(
            "MAINTENANCE RECOMMENDATION",
            recommendation,
            "#F2B65D"
        )

    else:
        dark_message(
            "NO CANDIDATE SELECTED",
            "No candidates match the selected filters. "
            "Change the filters to inspect a candidate.",
            "#F2B65D"
        )


# ============================================================
# PAGE 3: MAINTENANCE PLANNER
# ============================================================

elif page == "Maintenance Planner":

    section_heading(
        "Maintenance Operations",
        "Maintenance Planning Workspace",
        "Use the relative priority ranking to organise records "
        "for authorised maintenance review."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("High Priority", f"{high_priority:,}")
    c2.metric("Medium Priority", f"{medium_priority:,}")
    c3.metric("Low Priority", f"{low_priority:,}")

    st.divider()

    section_heading(
        "Action Queue",
        "High-priority maintenance candidates",
        "These records should be reviewed first under the current "
        "ranking approach. This is not an automatic work order."
    )

    if "rank" in df.columns:
        planner_df = df[
            df["priority_band"].str.upper() == "HIGH"
        ].sort_values("rank")
    else:
        planner_df = df[
            df["priority_band"].str.upper() == "HIGH"
        ]

    planner_columns = [
        "rank",
        "dt_maint_id",
        "risk_score",
        "anomaly_status",
        "breakdown_count",
        "corrective_count",
        "recommendation"
    ]

    planner_columns = [
        col for col in planner_columns
        if col in planner_df.columns
    ]

    if not planner_df.empty:
        st.dataframe(
            planner_df[planner_columns],
            use_container_width=True,
            hide_index=True
        )
    else:
        dark_message(
            "NO HIGH-PRIORITY RECORDS",
            "There are currently no records in the HIGH priority band.",
            "#43D6C0"
        )

    st.divider()

    section_heading(
        "Planning Guidance",
        "Recommended review workflow"
    )

    workflow = [
        (
            "01",
            "Review ranking",
            "Check the relative priority and historical indicators."
        ),
        (
            "02",
            "Verify records",
            "Confirm the maintenance entity and available field history."
        ),
        (
            "03",
            "Schedule inspection",
            "Arrange an inspection through authorised maintenance staff."
        ),
        (
            "04",
            "Record outcome",
            "Document the inspection findings and approved action."
        )
    ]

    for number, title, description in workflow:
        st.markdown(
            f"""
            <div class="panel">
                <div style="
                    color:#43D6C0;
                    font-size:12px;
                    font-weight:800;
                    letter-spacing:1px;
                ">{number}</div>
                <div style="
                    color:#FFFFFF;
                    font-size:17px;
                    font-weight:700;
                    margin:5px 0;
                ">{title}</div>
                <div style="
                    color:#AFC0D1;
                    font-size:13px;
                ">{description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    dark_message(
        "HUMAN APPROVAL REQUIRED",
        "GridSentinel AI provides decision support only. "
        "It does not automatically schedule, dispatch or approve "
        "maintenance work.",
        "#F2B65D"
    )


# ============================================================
# PAGE 4: METHODOLOGY
# ============================================================

elif page == "Methodology":

    section_heading(
        "Technical Documentation",
        "Methodology and System Design",
        "An overview of the current prototype's data processing, "
        "ranking and anomaly detection approach."
    )

    with st.expander(
        "01 | Historical Data Processing",
        expanded=True
    ):
        st.write(
            "Historical maintenance notifications are loaded "
            "and grouped by maintenance entity ID. Available "
            "maintenance indicators are aggregated for analysis."
        )

    with st.expander("02 | Heuristic Risk Scoring"):
        st.write(
            "A transparent heuristic score is calculated using "
            "breakdown, corrective and preventive maintenance "
            "history, along with recency."
        )

    with st.expander("03 | Anomaly Detection"):
        st.write(
            "Isolation Forest identifies unusual patterns among "
            "the candidate records using aggregated historical "
            "maintenance indicators."
        )

    with st.expander("04 | Relative Priority Ranking"):
        st.write(
            "Candidates are sorted by the heuristic score and "
            "assigned relative priority bands for review."
        )

    with st.expander("05 | Maintenance Decision Support"):
        st.write(
            "The dashboard displays candidate explanations and "
            "suggested actions to support human review."
        )

    st.divider()

    section_heading(
        "Model Transparency",
        "Important Limitations"
    )

    dark_message(
        "RISK SCORE",
        "The displayed score is a heuristic based on historical "
        "maintenance activity. It is not a calibrated probability "
        "of future transformer failure.",
        "#43D6C0"
    )

    dark_message(
        "ANOMALY DETECTION",
        "Isolation Forest identifies unusual patterns within "
        "the candidate dataset. An anomaly flag does not confirm "
        "an actual fault or breakdown.",
        "#58A6FF"
    )

    dark_message(
        "DATA LIMITATION",
        "The supplied maintenance entity IDs are not verified "
        "transformer IDs and cannot be reliably joined to the "
        "transformer master data.",
        "#F2B65D"
    )

    dark_message(
        "HUMAN SUPERVISION",
        "GridSentinel AI is a maintenance prioritisation prototype. "
        "Field inspection and authorised human approval remain "
        "necessary before maintenance action.",
        "#E6A0A0"
    )

    st.divider()

    section_heading(
        "System Information",
        "Current Dataset Summary"
    )

    info1, info2, info3 = st.columns(3)

    info1.metric("Candidate Records", f"{total_candidates:,}")
    info2.metric("Historical Matches", f"{historical_matches:,}")
    info3.metric("Unusual Patterns", f"{unusual_patterns:,}")


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    <strong style="color:#AFC0D1;">
        GRIDSENTINEL AI
    </strong>
    &nbsp; | &nbsp; TEAM 3REX
    &nbsp; | &nbsp; ODISHA ENERGY INNOVATION HACKATHON 2027
    <br><br>
    Human-supervised maintenance decision support
</div>
""", unsafe_allow_html=True)
