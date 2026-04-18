"""
Page 2: Logs Viewer
Full logs table with filters and CSV export.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import sys, os

# Allow importing from parent directory
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_session_state, get_logs_df, CUSTOM_CSS

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Logs Viewer – LAN Security",
    page_icon="📋",
    layout="wide",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
init_session_state()

# ── Title ─────────────────────────────────────────────────────────────────────
st.markdown('<h1 class="page-title">📋 Security Logs Viewer</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Complete audit trail — filter, search, and export all access events</p>',
    unsafe_allow_html=True,
)

logs_df = get_logs_df()

if logs_df.empty:
    st.markdown(
        '<div class="empty-state" style="padding:40px">'
        '🔍 No logs yet. Go to the <b>Dashboard</b> and simulate some activity.'
        '</div>',
        unsafe_allow_html=True,
    )
    st.stop()

# ── Filters ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🔍 Filter Logs</div>', unsafe_allow_html=True)
fc1, fc2, fc3 = st.columns(3)

with fc1:
    status_filter = st.multiselect(
        "Filter by Status",
        options=["SUCCESS", "FAILED", "BLOCKED"],
        default=["SUCCESS", "FAILED", "BLOCKED"],
    )
with fc2:
    unique_ips = ["All"] + sorted(logs_df["IP Address"].unique().tolist())
    ip_filter = st.selectbox("Filter by IP Address", unique_ips)
with fc3:
    unique_users = ["All"] + sorted(logs_df["Username"].unique().tolist())
    user_filter = st.selectbox("Filter by Username", unique_users)

# Apply filters
filtered = logs_df.copy()
if status_filter:
    filtered = filtered[filtered["Status"].isin(status_filter)]
if ip_filter != "All":
    filtered = filtered[filtered["IP Address"] == ip_filter]
if user_filter != "All":
    filtered = filtered[filtered["Username"] == user_filter]

st.markdown("<br>", unsafe_allow_html=True)

# ── Summary Metrics ───────────────────────────────────────────────────────────
m1, m2, m3, m4, m5 = st.columns(5)
metrics = [
    ("📊", len(filtered), "Showing", "metric-blue"),
    ("✅", len(filtered[filtered["Status"] == "SUCCESS"]), "Successful", "metric-green"),
    ("❌", len(filtered[filtered["Status"] == "FAILED"]), "Failed", "metric-red"),
    ("🚫", len(filtered[filtered["Status"] == "BLOCKED"]), "Blocked", "metric-orange"),
    ("🌐", filtered["IP Address"].nunique(), "Unique IPs", "metric-blue"),
]
for col, (icon, val, label, cls) in zip([m1, m2, m3, m4, m5], metrics):
    with col:
        st.markdown(
            f'<div class="metric-card {cls}">'
            f'<div class="metric-icon">{icon}</div>'
            f'<div class="metric-value">{val}</div>'
            f'<div class="metric-label">{label}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Styled Table ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📋 Full Log Table</div>', unsafe_allow_html=True)

display = filtered.iloc[::-1].copy()  # newest first

def color_status(val):
    if val == "SUCCESS":
        return "color: #00ff9d; font-weight: bold; background: rgba(0,255,157,0.05)"
    elif val == "FAILED":
        return "color: #ff3860; font-weight: bold; background: rgba(255,56,96,0.05)"
    elif val == "BLOCKED":
        return "color: #ff9f43; font-weight: bold; background: rgba(255,159,67,0.05)"
    return ""

styled_df = display.style.applymap(color_status, subset=["Status"])
st.dataframe(styled_df, use_container_width=True, hide_index=True, height=420)

st.markdown("<br>", unsafe_allow_html=True)

# ── Export ────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">💾 Export</div>', unsafe_allow_html=True)

ec1, ec2 = st.columns([2, 4])
with ec1:
    csv_data = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered Logs as CSV",
        data=csv_data,
        file_name=f"lan_security_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True,
    )
with ec2:
    all_csv = logs_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download ALL Logs as CSV",
        data=all_csv,
        file_name=f"lan_security_all_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Per-IP Analysis ───────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🌐 Per-IP Breakdown</div>', unsafe_allow_html=True)

ip_summary = (
    filtered.groupby("IP Address")["Status"]
    .value_counts()
    .unstack(fill_value=0)
    .reset_index()
)
# Ensure all columns exist
for col in ["SUCCESS", "FAILED", "BLOCKED"]:
    if col not in ip_summary.columns:
        ip_summary[col] = 0

ip_summary["Total"] = ip_summary[["SUCCESS", "FAILED", "BLOCKED"]].sum(axis=1)
ip_summary = ip_summary.sort_values("Total", ascending=False)

st.dataframe(ip_summary, use_container_width=True, hide_index=True)
