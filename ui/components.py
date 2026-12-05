import streamlit as st


def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --navy:#14243a; --muted:#718096; --line:#e8edf3; --blue:#315efb; --bg:#f6f8fb; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:var(--bg); color:var(--navy); }
    [data-testid="stSidebar"] { background:#fff; border-right:1px solid var(--line); }
    [data-testid="stSidebar"] > div:first-child { padding-top:1.3rem; }
    .brand-lockup { display:flex; align-items:center; gap:12px; padding:8px 4px 26px; }
    .brand-mark { width:42px;height:42px;border-radius:13px;background:#183b67;color:white;display:flex;align-items:center;justify-content:center;font:800 22px Manrope; }
    .brand-name { font:800 20px Manrope;color:#14243a;letter-spacing:-.6px; }
    .brand-caption { font-size:8px;letter-spacing:1.1px;color:#8995a5;margin-top:2px; }
    .sidebar-label { font-size:10px;letter-spacing:1.5px;font-weight:700;color:#9aa5b3;margin:4px 0 12px 8px; }
    [data-testid="stSidebar"] .stButton button { border:0;border-radius:10px;text-align:left;padding:10px 13px;font-weight:600;color:#596779;background:transparent; }
    [data-testid="stSidebar"] .stButton button[kind="primary"] { background:#edf2ff;color:#234dc7; }
    .sidebar-bottom { position:relative;margin-top:26px;padding:14px 8px;border-top:1px solid var(--line); }
    .connection-row { display:flex;align-items:center;gap:8px;font-size:12px;color:#526174;margin:8px 0; }
    .connection-state { margin-left:auto;color:#8995a5;font-size:11px; }
    .status-dot { width:7px;height:7px;border-radius:50%;display:inline-block;background:#d7a33d; }
    .status-dot.online { background:#1fa779; }.status-dot.offline { background:#d65b62; }.status-dot.optional { background:#d7a33d; }
    .page-kicker { color:#315efb;font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:8px; }
    .page-title { font:800 30px Manrope;color:#15263d;letter-spacing:-1.1px;margin:0; }
    .page-subtitle { color:#7b8797;font-size:14px;margin:6px 0 22px; }
    .surface-card { background:#fff;border:1px solid #e9edf3;border-radius:16px;padding:20px 22px;margin-bottom:16px;box-shadow:0 3px 14px rgba(22,42,68,.025); }
    .metric-card { background:#fff;border:1px solid #e9edf3;border-radius:15px;padding:17px 18px;min-height:112px; }
    .metric-label { color:#8591a0;font-size:12px;font-weight:600; }
    .metric-value { color:#182b45;font:800 27px Manrope;margin-top:8px;letter-spacing:-.6px; }
    .metric-note { color:#9aa5b3;font-size:11px;margin-top:2px; }
    .quick-card { background:#fff;border:1px solid #e9edf3;border-radius:15px;padding:18px;height:100%; }
    .quick-icon { width:36px;height:36px;border-radius:11px;background:#edf2ff;color:#315efb;display:flex;align-items:center;justify-content:center;font-size:17px;margin-bottom:12px; }
    .quick-title { font:700 15px Manrope;color:#1b2d45;margin-bottom:5px; }
    .quick-desc { color:#8793a2;font-size:12px;line-height:1.55; }
    .result-box { background:#fff;border:1px solid #e8edf3;border-radius:15px;padding:22px;margin-top:16px; }
    .agent-pill { display:inline-block;background:#eef3ff;color:#3155c9;border-radius:30px;padding:5px 10px;font-size:11px;font-weight:700;margin:3px 4px 3px 0; }
    div.stButton > button { border-radius:10px;font-weight:600;min-height:42px; }
    div.stButton > button[kind="primary"] { background:#244fba;border-color:#244fba; }
    .stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"],.stNumberInput input { border-radius:10px; }
    h1,h2,h3 { font-family:'Manrope',sans-serif!important;letter-spacing:-.4px; }
    [data-testid="stMetric"] { background:#fff;border:1px solid var(--line);padding:14px;border-radius:13px; }
    .stProgress > div > div > div > div { background:#315efb; }
    footer { visibility:hidden; }
    </style>
    """, unsafe_allow_html=True)


def render_header(title, subtitle, kicker="TALEEMAI WORKSPACE"):
    st.markdown(
        f'<div class="page-kicker">{kicker}</div><h1 class="page-title">{title}</h1>'
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


def render_agent_status(statuses=None):
    statuses = statuses or {}
    agents = [
        ("Manager Agent", "Coordinates and reviews"),
        ("Research Agent", "Sources and syllabus"),
        ("Subject Tutor", "Explains concepts"),
        ("Quiz Agent", "Builds assessments"),
        ("Performance Analyst", "Plans improvement"),
    ]
    with st.expander("Agent workspace · execution overview", expanded=False):
        cols = st.columns(5)
        for col, (name, description) in zip(cols, agents):
            state = statuses.get(name, "Waiting")
            col.markdown(f"**{name}**")
            col.caption(description)
            col.caption(f"Status: {state}")
