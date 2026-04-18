"""
Page 3: About Project
Explains LAN security concepts and the simulation features.
"""

import streamlit as st
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import CUSTOM_CSS, init_session_state

st.set_page_config(
    page_title="About – LAN Security Dashboard",
    page_icon="ℹ️",
    layout="wide",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
init_session_state()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown('<h1 class="page-title">🔐 About This Project</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">LAN Security Breach Simulation — An educational cybersecurity tool</p>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="about-card">
        <h3>⚠️ DISCLAIMER</h3>
        <p>
        This application is a <b style="color:#00ff9d">100% safe educational simulation</b>.
        It contains <b>no real hacking tools</b>, no exploits, and no harmful code.
        All "attacks" are purely simulated within the application's own state —
        no actual network traffic is generated or intercepted.
        The purpose is to <b>visualise</b> how an Intrusion Detection System (IDS) works.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Two-column layout ─────────────────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        <div class="about-card">
            <h3>🌐 What is a LAN?</h3>
            <p>
            A <b>Local Area Network (LAN)</b> is a group of devices connected within a
            limited area — an office, home, or campus. LANs are the backbone of internal
            corporate infrastructure and are frequently targeted by malicious actors seeking
            to gain unauthorised access to sensitive resources.
            </p>
            <p>
            Common LAN attack vectors include:
            </p>
            <ul>
                <li>Brute-force login attempts against SSH/RDP/web portals</li>
                <li>ARP spoofing and man-in-the-middle (MitM) attacks</li>
                <li>Password spraying across multiple accounts</li>
                <li>Lateral movement after initial compromise</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="about-card">
            <h3>🛡️ What is an IDS?</h3>
            <p>
            An <b>Intrusion Detection System (IDS)</b> monitors network traffic and system
            activity for suspicious behaviour. When a threat is identified, the IDS raises
            an alert and — in its active form (IPS, Intrusion <i>Prevention</i> System) —
            takes automated countermeasures such as blocking the offending IP address.
            </p>
            <p>
            This simulation implements a simplified IDS that:
            </p>
            <ul>
                <li>Counts failed login attempts per IP in real time</li>
                <li>Automatically blocks any IP after 3 consecutive failures</li>
                <li>Logs all events with timestamps for audit trails</li>
                <li>Raises visual alerts when attack patterns are detected</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="about-card">
            <h3>🚨 What is a Brute-Force Attack?</h3>
            <p>
            A <b>brute-force attack</b> systematically tries every possible password
            (or a dictionary of common passwords) until the correct one is found.
            This is one of the oldest and most common attack techniques.
            </p>
            <p>
            Defences against brute-force attacks include:
            </p>
            <ul>
                <li><b>Account lockout</b> after N failed attempts</li>
                <li><b>Rate limiting</b> (slow down repeated attempts)</li>
                <li><b>IP blocking</b> (as implemented here)</li>
                <li><b>MFA</b> (Multi-Factor Authentication)</li>
                <li><b>CAPTCHA</b> challenges</li>
                <li><b>Strong password policies</b></li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="about-card">
            <h3>📊 Dashboard Features</h3>
            <ul>
                <li>🔐 <b>Login Simulation Panel</b> — test credentials against the IDS</li>
                <li>🚨 <b>Real-time IDS</b> — auto-blocks after 3 failures</li>
                <li>💥 <b>Brute Force Simulator</b> — animates a multi-attempt attack</li>
                <li>📋 <b>Audit Logs</b> — timestamped, colour-coded activity table</li>
                <li>🚫 <b>Blocked IP Manager</b> — view & unblock flagged addresses</li>
                <li>📈 <b>Live Charts</b> — attempts over time & per-IP distribution</li>
                <li>⚠️ <b>Alert Feed</b> — recent security events at a glance</li>
                <li>💾 <b>CSV Export</b> — download filtered or full logs</li>
                <li>🔄 <b>Reset Button</b> — wipe all state and start fresh</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── How It Works ──────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-header">⚙️ How the Simulation Works</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="terminal-block">
[SYSTEM] LAN Security Simulation — Detection Logic
=====================================================

STEP 1 — Login Attempt Received
  ├── Check: Is source IP in BLOCKED list?
  │     ├── YES → Log as BLOCKED, reject immediately
  │     └── NO  → Proceed to credential check

STEP 2 — Credential Validation
  ├── Password matches whitelist? → Log as SUCCESS ✅
  └── Password wrong?            → Log as FAILED  ❌
        └── Increment failed_count[IP]

STEP 3 — IDS Threshold Check
  └── failed_count[IP] >= 3?
        ├── YES → Block IP, raise ALERT 🚨
        └── NO  → Continue monitoring

STEP 4 — Brute Force Pattern Detection
  └── Multiple rapid failures from same IP
        → Auto-block + system-wide ALERT

[IDS] Monitoring all events in real time...
[IDS] System status: SAFE / UNDER ATTACK (dynamic)
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<br>", unsafe_allow_html=True)

# ── Tech Stack ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🧰 Tech Stack</div>', unsafe_allow_html=True)
t1, t2, t3, t4 = st.columns(4)

tech = [
    ("🐍", "Python 3.10+", "Core language"),
    ("⚡", "Streamlit", "Web framework & UI"),
    ("🐼", "Pandas", "Data manipulation & logs"),
    ("🎨", "Custom CSS", "Cyber dark-theme styling"),
]
for col, (icon, name, desc) in zip([t1, t2, t3, t4], tech):
    with col:
        st.markdown(
            f'<div class="about-card" style="text-align:center">'
            f'<div style="font-size:2rem">{icon}</div>'
            f'<div style="font-family:\'Share Tech Mono\',monospace;color:#00c8ff;font-size:1rem;margin:6px 0">{name}</div>'
            f'<div style="color:#4a7fa5;font-size:0.85rem">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Run Instructions ──────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🚀 How to Run</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="terminal-block">
# 1. Install dependencies
pip install streamlit pandas

# 2. Run the application
streamlit run app.py

# The dashboard will open at http://localhost:8501
# Navigate between pages using the sidebar on the left.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    '<div class="hint-box">🎓 <b>Educational Purpose Only.</b> '
    'This project was built to demonstrate network security concepts in a safe, visual, '
    'and interactive way. No actual network communication takes place.</div>',
    unsafe_allow_html=True,
)
