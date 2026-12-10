"""Shared dark-luxury styling for every Streamlit screen (not the landing iframe)."""

import streamlit as st

BASE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap');
:root {
    --bg: #05050a; --panel: rgba(13,13,22,.72); --panel-solid: #0d0d16;
    --line: rgba(255,255,255,.08); --line2: rgba(255,255,255,.14);
    --text: #f4f4f6; --muted: #9b9bab; --dim: #62627a;
    --violet: #8b5cf6; --indigo: #6366f1; --cyan: #22d3ee; --lilac: #c4b5fd;
    --grad: linear-gradient(120deg,#c4b5fd 0%,#818cf8 40%,#22d3ee 100%);
    --btn: linear-gradient(135deg,#8b5cf6 0%,#6366f1 55%,#4f46e5 100%);
}
html, body, [class*="st-"], button, input, textarea, select { font-family: "Geist", Inter, system-ui, sans-serif; }
[data-testid="stIconMaterial"], span[class*="material-symbols"], .material-symbols-rounded { font-family: "Material Symbols Rounded" !important; }
.serif { font-family: "Instrument Serif", Georgia, serif; font-style: italic; font-weight: 400; }
.grad { background: var(--grad); -webkit-background-clip: text; background-clip: text; color: transparent; }

[data-testid="stApp"], [data-testid="stAppViewContainer"] {
    color: var(--text);
    background:
        radial-gradient(900px 520px at 12% -10%, rgba(139,92,246,.28), transparent 60%),
        radial-gradient(800px 500px at 95% 5%, rgba(34,211,238,.13), transparent 60%),
        radial-gradient(700px 600px at 50% 110%, rgba(99,102,241,.18), transparent 60%),
        var(--bg) !important;
    background-attachment: fixed !important;
}
[data-testid="stAppViewContainer"]::before {
    content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
    background-image: linear-gradient(rgba(255,255,255,.03) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.03) 1px, transparent 1px);
    background-size: 64px 64px;
    mask-image: radial-gradient(ellipse 70% 55% at 50% 0%, #000 20%, transparent 75%);
    -webkit-mask-image: radial-gradient(ellipse 70% 55% at 50% 0%, #000 20%, transparent 75%);
}
[data-testid="stSidebar"] { display: none; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"], [data-testid="stStatusWidget"], [data-testid="stDecoration"], [data-testid="stAppDeployButton"] { display: none !important; }

[data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] label,
[data-testid="stMain"] [data-testid="stWidgetLabel"], [data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--text); }
[data-testid="stMain"] h1, [data-testid="stMain"] h2, [data-testid="stMain"] h3 { color: var(--text); font-weight: 600; padding: 0; }
[data-testid="stMain"] h1 { font-size: 30px; letter-spacing: -1px; }
[data-testid="stMain"] h2, [data-testid="stMain"] h3 { font-size: 17px; letter-spacing: -.3px; margin-top: .6rem; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }
[data-testid="stMain"] [data-testid="stWidgetLabel"] p { font-weight: 500; font-size: 13px; color: #d4d4dd; }

/* Buttons */
[data-testid="stMain"] button, [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"] {
    min-height: 42px; border-radius: 12px; border: 1px solid var(--line2); color: var(--text);
    background: rgba(255,255,255,.04); font-weight: 600; font-size: 13.5px;
    transition: transform .2s ease, box-shadow .25s ease, background .2s ease, border-color .2s ease; }
[data-testid="stMain"] button:hover { background: rgba(255,255,255,.08); border-color: rgba(167,139,250,.45); color: #fff; transform: translateY(-1px); }
[data-testid="stMain"] button:disabled { opacity: .4; transform: none; }
[data-testid="stMain"] button[kind="primary"], [data-testid="stMain"] button[kind="primaryFormSubmit"],
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {
    border: 0 !important; color: #fff !important; background: var(--btn) !important;
    box-shadow: 0 0 0 1px rgba(255,255,255,.18) inset, 0 10px 30px -8px rgba(139,92,246,.75); }
[data-testid="stMain"] button[kind="primary"]:hover, [data-testid="stMain"] button[kind="primaryFormSubmit"]:hover {
    box-shadow: 0 0 0 1px rgba(255,255,255,.25) inset, 0 16px 40px -8px rgba(139,92,246,.95); transform: translateY(-2px); }
[data-testid="stLinkButton"] a { border-radius: 12px; border: 1px solid var(--line2); color: var(--text) !important; background: rgba(255,255,255,.04); font-weight: 600; }
[data-testid="stLinkButton"] a:hover { border-color: rgba(167,139,250,.45); background: rgba(255,255,255,.08); }

/* Inputs */
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {
    color: var(--text) !important; background: rgba(255,255,255,.03) !important; border-radius: 12px; font-size: 14.5px; }
[data-testid="stTextInput"] > div > div, [data-testid="stTextArea"] > div > div {
    border-radius: 12px !important; border: 1px solid var(--line2) !important; background: rgba(255,255,255,.03) !important; transition: border-color .2s, box-shadow .2s; }
[data-testid="stTextInput"] > div > div:focus-within, [data-testid="stTextArea"] > div > div:focus-within {
    border-color: rgba(167,139,250,.7) !important; box-shadow: 0 0 0 4px rgba(139,92,246,.15); }
input::placeholder, textarea::placeholder { color: var(--dim) !important; }

/* Alerts, spinners */
[data-testid="stAlert"] { border-radius: 14px; border: 1px solid var(--line2); background: rgba(255,255,255,.035) !important; }
[data-testid="stAlert"] * { color: #e4e4ea !important; }
[data-testid="stSpinner"], [data-testid="stSpinner"] * { color: var(--muted) !important; }

.brand { display: flex; align-items: center; gap: 12px; }
.brand-mark { display: grid; width: 36px; height: 36px; place-items: center; border-radius: 11px; background: var(--btn);
              box-shadow: 0 0 0 1px rgba(255,255,255,.15) inset, 0 8px 26px rgba(139,92,246,.45); flex: 0 0 36px; }
.brand-mark svg { width: 19px; height: 19px; }

/* ===== ANIMATIONS ===== */
/* Drifting glow orbs behind everything */
[data-testid="stAppViewContainer"]::after {
    content: ""; position: fixed; width: 700px; height: 700px; left: -200px; top: -250px; border-radius: 50%;
    pointer-events: none; z-index: 0; will-change: transform;
    background: radial-gradient(circle, rgba(139,92,246,.35), transparent 65%);
    animation: orbDrift 16s ease-in-out infinite alternate;
}
@keyframes orbDrift { 0% { transform: translate(0,0) scale(1); } 50% { transform: translate(55vw,30vh) scale(1.2); } 100% { transform: translate(20vw,60vh) scale(.9); } }
/* Moving grid */
@keyframes gridMove { to { background-position: 64px 64px, 64px 64px; } }
/* Page entrance */
[data-testid="stMainBlockContainer"] { animation: pageIn .7s cubic-bezier(.2,.8,.2,1) both; }
@keyframes pageIn { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
/* Shimmering gradient text */
.grad { background-size: 200% auto; animation: shimmer 4s linear infinite; }
@keyframes shimmer { to { background-position: 200% center; } }
/* Brand logo glow pulse */
.brand-mark { animation: glowPulse 3s ease-in-out infinite; }
@keyframes glowPulse { 0%,100% { box-shadow: 0 0 0 1px rgba(255,255,255,.15) inset, 0 8px 26px rgba(139,92,246,.45); }
                       50% { box-shadow: 0 0 0 1px rgba(255,255,255,.25) inset, 0 8px 40px rgba(139,92,246,.9), 0 0 60px rgba(34,211,238,.3); } }
/* Primary button: light sweep */
[data-testid="stMain"] button[kind="primary"], [data-testid="stMain"] button[kind="primaryFormSubmit"] { position: relative; overflow: hidden; }
[data-testid="stMain"] button[kind="primary"]::after, [data-testid="stMain"] button[kind="primaryFormSubmit"]::after {
    content: ""; position: absolute; top: 0; left: 0; width: 40%; height: 100%; pointer-events: none; will-change: transform;
    background: linear-gradient(100deg, transparent, rgba(255,255,255,.35), transparent); animation: sweep 3.2s ease-in-out infinite; }
@keyframes sweep { 0% { transform: translateX(-150%) skewX(-20deg); } 60%,100% { transform: translateX(350%) skewX(-20deg); } }
[data-testid="stMain"] button:active { transform: scale(.97) !important; }
/* Forms and panels float in */
[data-testid="stForm"] { animation: pageIn .8s .1s cubic-bezier(.2,.8,.2,1) both; }
.auth-panel { animation: pageIn .8s cubic-bezier(.2,.8,.2,1) both; }
.auth-list li { animation: slideIn .6s cubic-bezier(.2,.8,.2,1) both; }
.auth-list li:nth-child(1) { animation-delay: .3s; } .auth-list li:nth-child(2) { animation-delay: .45s; } .auth-list li:nth-child(3) { animation-delay: .6s; }
@keyframes slideIn { from { opacity: 0; transform: translateX(-16px); } to { opacity: 1; transform: none; } }
/* Scorecard: rings fill up, tiles pop, bars grow, tags cascade */
@property --p { syntax: '<number>'; inherits: true; initial-value: 0; }
.ring { animation: ringFill 1.6s cubic-bezier(.2,.8,.2,1) both; }
@keyframes ringFill { from { --p: 0; } }
.score-tile { animation: popIn .7s cubic-bezier(.2,.9,.3,1.2) both; transition: transform .3s ease; }
.score-tile:nth-child(2) { animation-delay: .15s; }
.score-tile:hover { transform: translateY(-4px); }
@keyframes popIn { from { opacity: 0; transform: translateY(18px) scale(.95); } to { opacity: 1; transform: none; } }
.bar i { animation: grow 1.2s cubic-bezier(.2,.8,.2,1) both; transform-origin: left; }
@keyframes grow { from { transform: scaleX(0); } }
.tags span { animation: popIn .5s cubic-bezier(.2,.9,.3,1.2) both; transition: transform .2s, box-shadow .2s; }
.tags span:nth-child(1){animation-delay:.1s}.tags span:nth-child(2){animation-delay:.2s}.tags span:nth-child(3){animation-delay:.3s}.tags span:nth-child(4){animation-delay:.4s}.tags span:nth-child(5){animation-delay:.5s}
.tags span:hover { transform: translateY(-2px); box-shadow: 0 0 20px -4px rgba(139,92,246,.8); }
.project { animation: popIn .7s .3s both; background-size: 200% 200%; }
/* Expanders and choose cards lift on hover */
[data-testid="stExpander"] { transition: transform .25s ease, box-shadow .25s ease, border-color .25s; }
[data-testid="stExpander"]:hover { transform: translateY(-2px); box-shadow: 0 14px 40px -16px rgba(139,92,246,.6); }
.st-key-choose [data-testid="stColumn"] { transition: transform .3s ease, box-shadow .3s ease; animation: popIn .6s both; }
.st-key-choose [data-testid="stColumn"]:nth-child(2) { animation-delay: .12s; }
.st-key-choose [data-testid="stColumn"]:hover { transform: translateY(-4px); box-shadow: 0 20px 50px -20px rgba(139,92,246,.7); }
/* Interviewer avatar ring spins */
.av:not(.user) { animation: spinRing 4s linear infinite; }
.av:not(.user) b { animation: spinRing 4s linear infinite reverse; }
@keyframes spinRing { to { transform: rotate(360deg); } }
/* Question labels and text boxes */
.q-label { animation: slideIn .6s both; }
.page-title { animation: pageIn .7s both; }
.minutes svg { animation: spinRing 6s linear infinite; }
</style>
"""

BRAND_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    '<path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/>'
    '<path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/>'
    '<circle cx="12" cy="12" r="2" fill="white"/></svg>'
)


def apply_base_theme():
    """Inject the shared dark theme."""
    st.markdown(BASE_CSS, unsafe_allow_html=True)
