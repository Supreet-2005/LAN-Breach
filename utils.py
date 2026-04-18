"""
utils.py – Shared helpers for LAN Security Simulation Dashboard
"""

import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL DARK-THEME CSS
# ─────────────────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Exo+2:wght@400;600;700;800&display=swap');

/* ── Variables ─────────────────────────────────────────────────────────────── */
:root {
    --green:   #00ff9d;
    --cyan:    #00d4ff;
    --red:     #ff3860;
    --orange:  #ff9f43;
    --bg0:     #070b14;
    --bg1:     #0b1120;
    --bg2:     #0f1a30;
    --bg3:     #132038;
    --border:  #1a3050;
    --text:    #d0daea;
    --muted:   #4a6a8a;
    --mono:    'JetBrains Mono', monospace;
    --sans:    'Exo 2', sans-serif;
}

/* ── Base — SAFE selectors only, no [class*="css"] ─────────────────────────── */
.stApp {
    background-color: var(--bg0) !important;
    font-family: var(--sans) !important;
}
p, li, span, div {
    color: var(--text);
}

/* ── Sidebar ─────────────────────────────────────────────────────────────────*/
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(180deg, #0a1020 0%, var(--bg0) 100%) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Inputs ──────────────────────────────────────────────────────────────────*/
[data-testid="stTextInput"] input {
    background: #060d1a !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    color: var(--green) !important;
    font-family: var(--mono) !important;
    font-size: 0.85rem !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 2px rgba(0,255,157,0.15) !important;
    outline: none !important;
}

/* ── Buttons ─────────────────────────────────────────────────────────────────*/
.stButton > button {
    background: linear-gradient(135deg, #0a1e3a, #112a50) !important;
    color: var(--green) !important;
    border: 1px solid rgba(0,255,157,0.45) !important;
    border-radius: 4px !important;
    font-family: var(--mono) !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    transition: all 0.18s ease !important;
}
.stButton > button:hover {
    background: rgba(0,255,157,0.08) !important;
    border-color: var(--green) !important;
    box-shadow: 0 0 16px rgba(0,255,157,0.2) !important;
    transform: translateY(-1px) !important;
    color: #fff !important;
}

/* ── Slider ──────────────────────────────────────────────────────────────────*/
[data-testid="stSlider"] [role="slider"] {
    background: var(--green) !important;
    box-shadow: 0 0 8px var(--green) !important;
}

/* ── Progress bar ────────────────────────────────────────────────────────────*/
[data-testid="stProgress"] > div > div > div > div {
    background: linear-gradient(90deg, var(--cyan), var(--green)) !important;
    box-shadow: 0 0 8px rgba(0,255,157,0.4) !important;
    border-radius: 4px !important;
}

/* ── Scrollbar ───────────────────────────────────────────────────────────────*/
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: var(--bg0); }
::-webkit-scrollbar-thumb { background: #1e3050; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(0,212,255,0.4); }

/* ═══════════════════════════════════════════════
   CUSTOM COMPONENT CLASSES
   ═══════════════════════════════════════════════ */

/* Page title */
.page-title {
    font-family: var(--sans) !important;
    font-size: 1.85rem !important;
    font-weight: 800 !important;
    color: #e8f2ff !important;
    letter-spacing: 1px !important;
    text-shadow: 0 0 28px rgba(0,212,255,0.25) !important;
    margin-bottom: 4px !important;
}
.page-subtitle {
    font-family: var(--mono) !important;
    font-size: 0.72rem !important;
    color: var(--muted) !important;
    letter-spacing: 2.5px !important;
    text-transform: uppercase !important;
    margin-bottom: 18px !important;
}

/* Sidebar logo */
.sidebar-logo {
    font-family: var(--mono);
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: 6px;
    color: #e8f0ff;
    padding: 14px 0 10px;
    text-align: center;
    text-shadow: 0 0 20px rgba(0,212,255,0.5);
}
.sidebar-logo::after {
    content: '';
    display: block;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--cyan), transparent);
    margin-top: 10px;
    animation: glow-line 3s ease-in-out infinite;
}
@keyframes glow-line {
    0%, 100% { opacity: 0.3; }
    50%       { opacity: 1; }
}

/* Status badge */
.status-badge {
    font-family: var(--mono);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    border: 1px solid currentColor;
    border-radius: 4px;
    padding: 9px 14px;
    text-align: center;
    animation: badge-pulse 2.5s ease-in-out infinite;
}
@keyframes badge-pulse {
    0%, 100% { opacity: 1; }
    50%       { opacity: 0.55; }
}

/* Section header */
.section-header {
    font-family: var(--mono);
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--cyan);
    letter-spacing: 3px;
    text-transform: uppercase;
    border-bottom: 1px solid var(--border);
    padding-bottom: 8px;
    margin-bottom: 14px;
    padding-left: 10px;
    border-left: 3px solid var(--cyan);
}

/* Metric cards */
.metric-card {
    background: linear-gradient(145deg, var(--bg2), var(--bg1));
    border-radius: 8px;
    padding: 20px 16px 18px;
    text-align: center;
    border: 1px solid var(--border);
    transition: transform 0.22s ease, box-shadow 0.22s ease;
    margin-bottom: 8px;
    overflow: hidden;
    position: relative;
}
.metric-card::after {
    content: '';
    position: absolute;
    top: 0; left: -120%;
    width: 80%; height: 100%;
    background: linear-gradient(105deg, transparent 40%, rgba(255,255,255,0.035) 50%, transparent 60%);
    animation: card-shimmer 4s ease-in-out infinite;
}
@keyframes card-shimmer {
    0%  { left: -120%; }
    60% { left: 130%; }
    100%{ left: 130%; }
}
.metric-card:hover { transform: translateY(-4px); }
.metric-icon { font-size: 1.5rem; margin-bottom: 8px; }
.metric-value {
    font-family: var(--mono);
    font-size: 2.4rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: -1px;
}
.metric-label {
    font-family: var(--mono);
    font-size: 0.62rem;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: var(--muted);
    margin-top: 8px;
}
.metric-blue   { border-top: 3px solid var(--cyan); }
.metric-blue   .metric-value { color: var(--cyan); text-shadow: 0 0 18px rgba(0,212,255,0.35); }
.metric-blue:hover { box-shadow: 0 8px 28px rgba(0,212,255,0.1); }
.metric-red    { border-top: 3px solid var(--red); }
.metric-red    .metric-value { color: var(--red); text-shadow: 0 0 18px rgba(255,56,96,0.35); }
.metric-red:hover { box-shadow: 0 8px 28px rgba(255,56,96,0.1); }
.metric-orange { border-top: 3px solid var(--orange); }
.metric-orange .metric-value { color: var(--orange); text-shadow: 0 0 18px rgba(255,159,67,0.35); }
.metric-orange:hover { box-shadow: 0 8px 28px rgba(255,159,67,0.1); }
.metric-green  { border-top: 3px solid var(--green); }
.metric-green  .metric-value { color: var(--green); text-shadow: 0 0 18px rgba(0,255,157,0.35); }
.metric-green:hover { box-shadow: 0 8px 28px rgba(0,255,157,0.1); }

/* Cyber spinner */
.cyber-spinner {
    display: flex;
    align-items: center;
    gap: 14px;
    background: var(--bg2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--cyan);
    border-radius: 6px;
    padding: 14px 18px;
    margin: 8px 0;
    font-family: var(--mono);
    font-size: 0.76rem;
    color: var(--cyan);
    letter-spacing: 1.5px;
}
.spinner-ring {
    width: 22px; height: 22px;
    border: 2px solid rgba(0,212,255,0.15);
    border-top: 2px solid var(--cyan);
    border-radius: 50%;
    flex-shrink: 0;
    animation: spin 0.75s linear infinite;
    box-shadow: 0 0 8px rgba(0,212,255,0.25);
}
@keyframes spin { to { transform: rotate(360deg); } }

/* Bouncing dots */
.cyber-dots {
    display: flex;
    align-items: center;
    gap: 12px;
    font-family: var(--mono);
    font-size: 0.73rem;
    color: var(--orange);
    letter-spacing: 1px;
    padding: 8px 0;
}
.dots-container { display: flex; gap: 5px; }
.dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--orange);
    box-shadow: 0 0 6px var(--orange);
    animation: dot-bounce 1.2s ease-in-out infinite;
}
.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes dot-bounce {
    0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
    40%           { transform: scale(1.2); opacity: 1; }
}

/* Attack progress bar */
.attack-bar-wrap {
    background: var(--bg2);
    border: 1px solid rgba(255,56,96,0.25);
    border-radius: 6px;
    padding: 12px 16px;
    margin: 6px 0;
}
.attack-bar-label {
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--red);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
}
.attack-bar-track {
    height: 6px;
    background: rgba(255,56,96,0.1);
    border-radius: 3px;
    overflow: hidden;
}
.attack-bar-fill {
    height: 100%;
    border-radius: 3px;
    background: linear-gradient(90deg, #ff1a40, #ff6b80);
    box-shadow: 0 0 8px rgba(255,56,96,0.5);
    transition: width 0.15s ease;
}

/* Live ticker */
.ticker-wrap {
    background: var(--bg1);
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
    height: 36px;
    display: flex;
    align-items: center;
    margin-bottom: 16px;
    position: relative;
}
.ticker-label {
    background: var(--bg3);
    border-right: 1px solid var(--border);
    padding: 0 12px;
    height: 100%;
    display: flex;
    align-items: center;
    font-family: var(--mono);
    font-size: 0.62rem;
    color: var(--cyan);
    letter-spacing: 2.5px;
    text-transform: uppercase;
    white-space: nowrap;
    flex-shrink: 0;
}
.ticker-content {
    flex: 1;
    overflow: hidden;
    padding: 0 12px;
    font-family: var(--mono);
    font-size: 0.7rem;
    color: var(--muted);
    white-space: nowrap;
}
.ticker-text {
    display: inline-block;
    animation: ticker-scroll 22s linear infinite;
}
@keyframes ticker-scroll {
    from { transform: translateX(0); }
    to   { transform: translateX(-50%); }
}

/* Network node grid */
.node-grid { display: flex; gap: 8px; flex-wrap: wrap; margin: 6px 0 16px; }
.node {
    width: 9px; height: 9px;
    border-radius: 50%;
    background: var(--border);
}
.node.active  { background: var(--green); box-shadow: 0 0 6px var(--green); animation: node-pulse 2.5s ease-in-out infinite; }
.node.warning { background: var(--orange); box-shadow: 0 0 6px var(--orange); animation: node-pulse 1s ease-in-out infinite; }
.node.danger  { background: var(--red); box-shadow: 0 0 6px var(--red); animation: node-pulse 0.5s ease-in-out infinite; }
@keyframes node-pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.45; transform: scale(0.75); }
}

/* Alert items */
.alert-item {
    background: linear-gradient(90deg, rgba(255,56,96,0.05), transparent);
    border-left: 3px solid var(--red);
    border-radius: 0 5px 5px 0;
    padding: 9px 12px;
    margin-bottom: 6px;
    font-family: var(--mono);
    font-size: 0.69rem;
    color: #b0c0d8;
    line-height: 1.5;
    animation: alert-slide 0.3s ease;
}
@keyframes alert-slide {
    from { transform: translateX(-14px); opacity: 0; }
    to   { transform: translateX(0); opacity: 1; }
}

/* Blocked IP cards */
.blocked-ip-card {
    background: linear-gradient(135deg, #1e0508, #120204);
    border: 1px solid rgba(255,56,96,0.4);
    border-radius: 6px;
    padding: 10px 14px;
    font-family: var(--mono);
    font-size: 0.8rem;
    font-weight: 600;
    color: #ff7090;
    margin-bottom: 8px;
    text-align: center;
    letter-spacing: 1px;
    animation: block-pop 0.28s cubic-bezier(0.34,1.56,0.64,1);
}
@keyframes block-pop {
    from { transform: scale(0.88); opacity: 0; }
    to   { transform: scale(1); opacity: 1; }
}

/* Empty state */
.empty-state {
    background: var(--bg2);
    border: 1px dashed var(--border);
    border-radius: 8px;
    padding: 22px;
    text-align: center;
    color: var(--muted);
    font-family: var(--mono);
    font-size: 0.76rem;
    letter-spacing: 0.5px;
}

/* Hint box */
.hint-box {
    background: linear-gradient(90deg, rgba(0,255,157,0.04), transparent);
    border: 1px solid rgba(0,255,157,0.2);
    border-left: 4px solid var(--green);
    border-radius: 5px;
    padding: 12px 16px;
    font-family: var(--sans);
    font-size: 0.88rem;
    color: #80b898;
    line-height: 1.6;
}
.hint-box code {
    background: rgba(0,255,157,0.1);
    color: var(--green);
    padding: 2px 7px;
    border-radius: 3px;
    font-family: var(--mono);
    font-size: 0.82rem;
    font-weight: 600;
}

/* About page */
.about-card {
    background: linear-gradient(145deg, var(--bg2), var(--bg1));
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 22px 26px;
    margin-bottom: 16px;
}
.about-card h3 {
    font-family: var(--mono);
    font-size: 0.75rem;
    color: var(--cyan);
    margin-bottom: 12px;
    letter-spacing: 3px;
    text-transform: uppercase;
}
.about-card p, .about-card li {
    font-family: var(--sans);
    font-size: 0.95rem;
    color: #7a90b0;
    line-height: 1.75;
}
.terminal-block {
    background: #040a12;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 18px;
    font-family: var(--mono);
    font-size: 0.78rem;
    color: var(--green);
    white-space: pre-wrap;
    line-height: 1.7;
}
</style>
"""

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
def init_session_state():
    """Initialise all session state keys if they don't exist."""
    defaults = {
        "logs": [],          # list of dicts
        "blocked_ips": set(),
        "failed_counts": {},  # ip -> int
        "recent_alerts": [],
    }
    for key, default in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default


# ─────────────────────────────────────────────────────────────────────────────
# CORE LOGIC
# ─────────────────────────────────────────────────────────────────────────────
def log_attempt(ip: str, username: str, status: str):
    """Append a log entry."""
    entry = {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Date": datetime.now().strftime("%Y-%m-%d"),
        "IP Address": ip,
        "Username": username,
        "Status": status,
    }
    st.session_state["logs"].append(entry)


def check_ip_blocked(ip: str) -> bool:
    return ip in st.session_state.get("blocked_ips", set())


def block_ip(ip: str):
    st.session_state["blocked_ips"].add(ip)


def is_under_attack() -> bool:
    """True if any IP has ≥3 failed attempts in the last 30 logs."""
    logs = st.session_state.get("logs", [])
    recent = logs[-30:]
    failed_per_ip: dict[str, int] = {}
    for entry in recent:
        if entry["Status"] == "FAILED":
            failed_per_ip[entry["IP Address"]] = failed_per_ip.get(entry["IP Address"], 0) + 1
    return any(v >= 3 for v in failed_per_ip.values())


def generate_random_ip() -> str:
    return f"192.168.{random.randint(0,255)}.{random.randint(1,254)}"


# ─────────────────────────────────────────────────────────────────────────────
# ATTACK SIMULATION
# ─────────────────────────────────────────────────────────────────────────────
COMMON_USERNAMES = ["admin", "root", "user", "test", "guest", "administrator", "superuser"]
COMMON_PASSWORDS = ["123456", "password", "letmein", "abc123", "qwerty", "monkey", "dragon"]


def simulate_brute_force(attack_ip: str, count: int, progress_bar=None):
    """Simulate multiple failed login attempts from a single IP."""
    for i in range(count):
        username = random.choice(COMMON_USERNAMES)
        # Deliberately use wrong passwords for simulation
        wrong_passwords = ["wrong", "hack123", "crack", "nope", "failpass", "xXx", "pwned"]
        password = random.choice(wrong_passwords)

        if check_ip_blocked(attack_ip):
            log_attempt(attack_ip, username, "BLOCKED")
        else:
            log_attempt(attack_ip, username, "FAILED")
            st.session_state["failed_counts"][attack_ip] = (
                st.session_state["failed_counts"].get(attack_ip, 0) + 1
            )
            if st.session_state["failed_counts"][attack_ip] >= 3:
                block_ip(attack_ip)

        if progress_bar:
            progress_bar.progress((i + 1) / count, text=f"Attack attempt {i+1}/{count} from {attack_ip}...")
        time.sleep(0.15)

    if progress_bar:
        progress_bar.empty()


# ─────────────────────────────────────────────────────────────────────────────
# DATA HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def get_logs_df() -> pd.DataFrame:
    logs = st.session_state.get("logs", [])
    if not logs:
        return pd.DataFrame(columns=["Time", "Date", "IP Address", "Username", "Status"])
    return pd.DataFrame(logs)


def get_attempts_per_ip() -> pd.DataFrame:
    df = get_logs_df()
    if df.empty:
        return pd.DataFrame()
    counts = df.groupby("IP Address").size().reset_index(name="Attempts")
    return counts.set_index("IP Address")


def get_attempts_over_time() -> pd.DataFrame:
    df = get_logs_df()
    if df.empty:
        return pd.DataFrame()
    counts = df.groupby("Time").size().reset_index(name="Attempts")
    return counts.set_index("Time")