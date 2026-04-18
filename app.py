"""
LAN Security Breach Simulation Dashboard
========================================
A professional cybersecurity simulation for educational purposes.
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime
from utils import (
    init_session_state,
    log_attempt,
    check_ip_blocked,
    block_ip,
    get_logs_df,
    get_attempts_per_ip,
    get_attempts_over_time,
    simulate_brute_force,
    is_under_attack,
    generate_random_ip,
    CUSTOM_CSS,
)

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LAN Security Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject global dark-theme CSS
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
init_session_state()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<div class="sidebar-logo">🛡️ LAN<span style="color:#00ff9d"> SEC</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown("---")

    # System Status
    under_attack = is_under_attack()
    status_color = "#ff3860" if under_attack else "#00ff9d"
    status_label = "🔴 UNDER ATTACK" if under_attack else "🟢 SYSTEM SAFE"
    st.markdown(
        f'<div class="status-badge" style="border-color:{status_color};color:{status_color}">'
        f'{status_label}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown("### 🔐 Login Simulation")

    # Use a separate key to hold the default/random IP value so we never
    # write directly into the widget's own key (Streamlit forbids that).
    if "ip_default" not in st.session_state:
        st.session_state["ip_default"] = "192.168.1.10"

    col1, col2 = st.columns(2)
    with col1:
        attempt_btn = st.button("🔑 Attempt Login", use_container_width=True)
    with col2:
        rand_ip_btn = st.button("🎲 Random IP", use_container_width=True)

    if rand_ip_btn:
        st.session_state["ip_default"] = generate_random_ip()
        st.rerun()

    ip_input = st.text_input(
        "Target IP Address",
        value=st.session_state["ip_default"],
        key="ip_input",
    )
    username_input = st.text_input("Username", value="admin", key="username_input")
    password_input = st.text_input("Password", type="password", key="password_input")

    st.markdown("---")
    st.markdown("### 🚨 Attack Simulation")
    attack_ip = st.text_input("Attack Source IP", value="10.0.0.99", key="attack_ip")
    attack_count = st.slider("Number of Attempts", 3, 20, 8)
    brute_btn = st.button("💥 Simulate Brute Force", use_container_width=True)

    st.markdown("---")
    st.markdown("### ⚙️ Controls")
    reset_btn = st.button("🔄 Reset Simulation", use_container_width=True)

    if reset_btn:
        for key in ["logs", "blocked_ips", "failed_counts", "recent_alerts"]:
            if key in st.session_state:
                del st.session_state[key]
        init_session_state()
        st.success("Simulation reset!")
        st.rerun()


# ── Login Attempt Logic ───────────────────────────────────────────────────────
if attempt_btn:
    ip = st.session_state.get("ip_input", "")
    username = st.session_state.get("username_input", "")
    password = st.session_state.get("password_input", "")

    if not ip or not username:
        st.warning("⚠️ Please fill in IP and Username fields.")
    else:
        # Show spinner while "processing"
        login_ph = st.empty()
        login_ph.markdown(
            f'<div class="cyber-spinner">'
            f'<div class="spinner-ring"></div>'
            f'AUTHENTICATING &nbsp;<span style="color:#ff9f43">{username}</span>'
            f'&nbsp;@&nbsp;<span style="color:#00d4ff">{ip}</span>...'
            f'</div>',
            unsafe_allow_html=True,
        )
        time.sleep(0.6)
        login_ph.empty()

        blocked = check_ip_blocked(ip)
        if blocked:
            log_attempt(ip, username, "BLOCKED")
            st.session_state["recent_alerts"].insert(
                0, f"🚫 [{datetime.now().strftime('%H:%M:%S')}] Blocked IP {ip} attempted access"
            )
        else:
            success = password in ["admin123", "password", "1234", "root"]
            status = "SUCCESS" if success else "FAILED"
            log_attempt(ip, username, status)

            if status == "FAILED":
                st.session_state["failed_counts"][ip] = (
                    st.session_state["failed_counts"].get(ip, 0) + 1
                )
                if st.session_state["failed_counts"][ip] >= 3:
                    block_ip(ip)
                    st.session_state["recent_alerts"].insert(
                        0,
                        f"🚨 [{datetime.now().strftime('%H:%M:%S')}] IP {ip} auto-blocked after repeated failures",
                    )
        st.rerun()


# ── Brute Force Simulation ────────────────────────────────────────────────────
if brute_btn:
    attack_source = st.session_state.get("attack_ip", "10.0.0.99")

    # Animated spinner header
    spinner_ph = st.empty()
    spinner_ph.markdown(
        '<div class="cyber-spinner">'
        '<div class="spinner-ring"></div>'
        '&#x26A1; BRUTE FORCE SEQUENCE INITIATED — ANALYZING ATTACK VECTOR...'
        '</div>',
        unsafe_allow_html=True,
    )
    time.sleep(0.8)

    progress_bar = st.progress(0, text="")
    bar_label_ph = st.empty()
    attempt_ph = st.empty()

    for i in range(attack_count):
        pct = (i + 1) / attack_count
        username = random.choice(["admin", "root", "user", "test", "guest", "superuser"])

        progress_bar.progress(pct)

        bar_label_ph.markdown(
            f'<div class="cyber-dots">'
            f'<div class="dots-container"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div>'
            f'ATTEMPT {i+1}/{attack_count} &nbsp;&middot;&nbsp; USER: <span style="color:#ff9f43">{username}</span>'
            f'&nbsp;&middot;&nbsp; SRC: <span style="color:#ff3860">{attack_source}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

        attempt_ph.markdown(
            f'<div class="attack-bar-wrap">'
            f'<div class="attack-bar-label">'
            f'<span>PACKET STREAM</span><span>{int(pct*100)}% COMPLETE</span>'
            f'</div>'
            f'<div class="attack-bar-track">'
            f'<div class="attack-bar-fill" style="width:{int(pct*100)}%"></div>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        if check_ip_blocked(attack_source):
            log_attempt(attack_source, username, "BLOCKED")
        else:
            log_attempt(attack_source, username, "FAILED")
            st.session_state["failed_counts"][attack_source] = (
                st.session_state["failed_counts"].get(attack_source, 0) + 1
            )
            if st.session_state["failed_counts"][attack_source] >= 3:
                block_ip(attack_source)

        time.sleep(0.18)

    progress_bar.empty()
    bar_label_ph.empty()
    attempt_ph.empty()
    spinner_ph.markdown(
        '<div class="cyber-spinner" style="border-left-color:#ff3860;color:#ff3860;">'
        '<div class="spinner-ring" style="border-top-color:#ff3860;box-shadow:0 0 8px rgba(255,56,96,0.4)"></div>'
        f'&#x1F6A8; ATTACK BLOCKED &#x2014; IP {attack_source} ADDED TO DENY LIST'
        '</div>',
        unsafe_allow_html=True,
    )
    time.sleep(1.2)
    spinner_ph.empty()

    st.session_state["recent_alerts"].insert(
        0,
        f"&#x1F4A5; [{datetime.now().strftime('%H:%M:%S')}] Brute force attack from {attack_source} detected & blocked!",
    )
    st.rerun()


# ── Main Dashboard ────────────────────────────────────────────────────────────
st.markdown('<h1 class="page-title">🛡️ LAN Security Breach Simulation Dashboard</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Real-time intrusion detection & network security monitoring — Educational Simulation</p>',
    unsafe_allow_html=True,
)

# ── Live Ticker ───────────────────────────────────────────────────────────────
ticker_msg = (
    "SYS OK &nbsp;·&nbsp; IDS ACTIVE &nbsp;·&nbsp; FIREWALL ENABLED &nbsp;·&nbsp; "
    "MONITORING 24 NODES &nbsp;·&nbsp; ENCRYPTION: AES-256 &nbsp;·&nbsp; "
    "LAST SCAN: CLEAN &nbsp;·&nbsp; UPTIME: 99.98% &nbsp;·&nbsp; "
    "THREAT FEED: SYNCED &nbsp;·&nbsp; ZERO TRUST MODE: ON &nbsp;&nbsp;&nbsp;&nbsp;"
)
st.markdown(
    f'<div class="ticker-wrap">'
    f'<div class="ticker-label">LIVE</div>'
    f'<div class="ticker-content">'
    f'<span class="ticker-text">{ticker_msg * 2}</span>'
    f'</div></div>',
    unsafe_allow_html=True,
)

# ── Network Node Grid ─────────────────────────────────────────────────────────
under_attack_now = is_under_attack()
blocked_now = len(st.session_state.get("blocked_ips", set()))
nodes_html = '<div class="node-grid">'
for i in range(24):
    if i < blocked_now:
        cls = "danger"
    elif under_attack_now and i < blocked_now + 3:
        cls = "warning"
    else:
        cls = "active"
    nodes_html += f'<div class="node {cls}" title="Node {i+1}"></div>'
nodes_html += '</div>'
st.markdown(nodes_html, unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ── Metric Cards ──────────────────────────────────────────────────────────────
logs_df = get_logs_df()
total_attempts = len(logs_df)
attacks_detected = len(logs_df[logs_df["Status"] == "FAILED"]) if total_attempts > 0 else 0
blocked_count = len(st.session_state.get("blocked_ips", set()))
success_count = len(logs_df[logs_df["Status"] == "SUCCESS"]) if total_attempts > 0 else 0

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f'<div class="metric-card metric-blue">'
        f'<div class="metric-icon">📊</div>'
        f'<div class="metric-value">{total_attempts}</div>'
        f'<div class="metric-label">Total Attempts</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        f'<div class="metric-card metric-red">'
        f'<div class="metric-icon">🚨</div>'
        f'<div class="metric-value">{attacks_detected}</div>'
        f'<div class="metric-label">Attacks Detected</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        f'<div class="metric-card metric-orange">'
        f'<div class="metric-icon">🔒</div>'
        f'<div class="metric-value">{blocked_count}</div>'
        f'<div class="metric-label">Blocked IPs</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
with col4:
    st.markdown(
        f'<div class="metric-card metric-green">'
        f'<div class="metric-icon">✅</div>'
        f'<div class="metric-value">{success_count}</div>'
        f'<div class="metric-label">Successful Logins</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Charts Row ────────────────────────────────────────────────────────────────
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown('<div class="section-header">📈 Attempts Over Time</div>', unsafe_allow_html=True)
    time_data = get_attempts_over_time()
    if not time_data.empty:
        st.line_chart(time_data, use_container_width=True, height=220, color="#00ff9d")
    else:
        st.info("No data yet. Try simulating some login attempts.")

with chart_col2:
    st.markdown('<div class="section-header">📊 Attempts Per IP</div>', unsafe_allow_html=True)
    ip_data = get_attempts_per_ip()
    if not ip_data.empty:
        st.bar_chart(ip_data, use_container_width=True, height=220, color="#ff3860")
    else:
        st.info("No data yet. Try simulating some login attempts.")

st.markdown("<br>", unsafe_allow_html=True)

# ── Bottom Row: Logs + Alerts + Blocked IPs ───────────────────────────────────
log_col, alert_col = st.columns([2, 1])

with log_col:
    st.markdown('<div class="section-header">📋 Recent Activity Log</div>', unsafe_allow_html=True)
    if not logs_df.empty:
        recent = logs_df.tail(10).iloc[::-1].copy()

        def color_status(val):
            if val == "SUCCESS":
                return "color: #00ff9d; font-weight: bold"
            elif val == "FAILED":
                return "color: #ff3860; font-weight: bold"
            elif val == "BLOCKED":
                return "color: #ff9f43; font-weight: bold"
            return ""

        styled = recent.style.applymap(color_status, subset=["Status"])
        st.dataframe(styled, use_container_width=True, hide_index=True, height=260)
    else:
        st.markdown(
            '<div class="empty-state">No logs yet. Use the sidebar to simulate activity.</div>',
            unsafe_allow_html=True,
        )

with alert_col:
    st.markdown('<div class="section-header">⚠️ Recent Alerts</div>', unsafe_allow_html=True)
    alerts = st.session_state.get("recent_alerts", [])
    if alerts:
        for alert in alerts[:8]:
            color = "#ff3860" if "blocked" in alert.lower() or "attack" in alert.lower() else "#ff9f43"
            st.markdown(
                f'<div class="alert-item" style="border-left-color:{color}">{alert}</div>',
                unsafe_allow_html=True,
            )
    else:
        st.markdown(
            '<div class="empty-state">No alerts triggered yet.</div>',
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Blocked IPs Panel ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🚫 Blocked IP Addresses</div>', unsafe_allow_html=True)
blocked_ips = list(st.session_state.get("blocked_ips", set()))

if blocked_ips:
    cols = st.columns(min(len(blocked_ips), 4))
    for i, ip in enumerate(blocked_ips):
        with cols[i % 4]:
            st.markdown(
                f'<div class="blocked-ip-card">🔴 {ip}</div>',
                unsafe_allow_html=True,
            )
            if st.button(f"Unblock {ip}", key=f"unblock_{ip}"):
                st.session_state["blocked_ips"].discard(ip)
                st.session_state["failed_counts"].pop(ip, None)
                st.session_state["recent_alerts"].insert(
                    0,
                    f"✅ [{datetime.now().strftime('%H:%M:%S')}] IP {ip} manually unblocked",
                )
                st.rerun()
else:
    st.markdown(
        '<div class="empty-state">✅ No IPs currently blocked. System is clean.</div>',
        unsafe_allow_html=True,
    )

# ── Hint ─────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    '<div class="hint-box">💡 <b>Hint:</b> Valid passwords for simulation: <code>admin123</code>, '
    '<code>password</code>, <code>1234</code>, <code>root</code>. '
    'Everything else triggers a failed attempt. 3 failures = auto-block.</div>',
    unsafe_allow_html=True,
)