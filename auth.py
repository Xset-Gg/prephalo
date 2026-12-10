"""Account storage and Streamlit authentication screens."""

import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st

from theme import BRAND_SVG, apply_base_theme


AUTH_DB_PATH = Path(__file__).with_name("users.db")
PASSWORD_ITERATIONS = 600_000
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _initialize_database():
    """Create the local account table when it does not exist."""
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    email TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    password_salt BLOB NOT NULL,
                    password_hash BLOB NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )


def _password_hash(password, salt):
    """Derive a slow hash so stored passwords cannot be read directly."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PASSWORD_ITERATIONS
    )


def register_user(name, email, password):
    """Validate and save one new account, returning its normalized email."""
    name = name.strip()
    email = email.strip().lower()
    if not name or len(name) > 80:
        raise ValueError("Enter your name (up to 80 characters).")
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Enter a valid email address.")
    if len(password) < 8 or len(password) > 128:
        raise ValueError("Use a password between 8 and 128 characters.")

    salt = secrets.token_bytes(16)
    password_hash = _password_hash(password, salt)
    _initialize_database()
    try:
        with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO users (email, name, password_salt, password_hash)
                    VALUES (?, ?, ?, ?)
                    """,
                    (email, name, salt, password_hash),
                )
    except sqlite3.IntegrityError as error:
        raise ValueError("An account with this email already exists.") from error
    return email


def authenticate_user(email, password):
    """Return the normalized email only when the saved password matches."""
    email = email.strip().lower()
    if not EMAIL_PATTERN.fullmatch(email) or not password or len(password) > 128:
        return None
    _initialize_database()
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        row = connection.execute(
            "SELECT password_salt, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    if row is None:
        _password_hash(password, bytes(16))
        return None
    salt, expected_hash = row
    actual_hash = _password_hash(password, salt)
    return email if hmac.compare_digest(actual_hash, expected_hash) else None


def _apply_auth_styles():
    """Give the account screens the landing page's dark, premium look."""
    apply_base_theme()
    st.markdown(
        """
        <style>
        [data-testid="stMainBlockContainer"] { max-width: 1120px; padding-top: 3.2rem; padding-bottom: 3rem; position: relative; z-index: 1; }
        [data-testid="stHorizontalBlock"] { align-items: stretch; }
        [data-testid="stMain"] h1 { font-size: 38px; letter-spacing: -1.6px; margin-bottom: 0; }
        [data-testid="stForm"] {
            padding: 1.7rem; border-radius: 22px; border: 1px solid var(--line2);
            background: rgba(13,13,22,.95);
            box-shadow: 0 40px 80px -30px rgba(0,0,0,.9), 0 0 60px -30px rgba(139,92,246,.6);
        }
        .auth-brand { display: flex; align-items: center; gap: 12px; color: var(--text); font-size: 1.05rem; font-weight: 600; margin-bottom: 18px; }
        .auth-panel {
            position: relative; overflow: hidden; min-height: 470px; padding: 2.4rem; border-radius: 26px;
            border: 1px solid var(--line2);
            background:
                radial-gradient(ellipse 90% 70% at 0% 0%, rgba(139,92,246,.38), transparent 60%),
                radial-gradient(ellipse 70% 60% at 100% 100%, rgba(34,211,238,.18), transparent 60%),
                #0b0b14;
        }
        .auth-panel::after {
            content: ""; position: absolute; inset: 0; pointer-events: none;
            background-image: linear-gradient(rgba(255,255,255,.04) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.04) 1px, transparent 1px);
            background-size: 44px 44px; mask-image: linear-gradient(180deg, #000, transparent 80%); -webkit-mask-image: linear-gradient(180deg, #000, transparent 80%);
        }
        .auth-panel > * { position: relative; z-index: 1; }
        .auth-eyebrow { display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px; border-radius: 999px; border: 1px solid var(--line2);
                        background: rgba(255,255,255,.05); color: #d4d4dd; font-size: 12px; font-weight: 500; }
        .auth-eyebrow i { width: 6px; height: 6px; border-radius: 50%; background: var(--cyan); box-shadow: 0 0 10px var(--cyan); }
        .auth-panel h2 { margin: 22px 0 14px; color: var(--text); font-size: 2.6rem; line-height: 1.04; letter-spacing: -1.6px; font-weight: 600; }
        .auth-panel h2 .serif { font-size: 1.1em; }
        .auth-panel p { color: #b4b4c2; line-height: 1.7; font-size: 15px; max-width: 420px; }
        .auth-list { list-style: none; padding: 0; margin: 28px 0 0; }
        .auth-list li { display: flex; align-items: center; gap: 12px; margin: 14px 0; color: #e4e4ea; font-size: 14.5px; }
        .auth-list li span { display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; color: #fff; font-size: 11px;
                             background: var(--btn); box-shadow: 0 0 14px -2px rgba(139,92,246,.8); flex: 0 0 22px; }
        .auth-quote { margin-top: 34px; padding: 16px 18px; border-radius: 16px; border: 1px solid var(--line); background: rgba(0,0,0,.25); }
        .auth-quote p { margin: 0; color: #d4d4dd; font-size: 13.5px; }
        .auth-quote small { display: block; margin-top: 8px; color: var(--dim); font-size: 12px; }
        @media (max-width: 700px) {
            [data-testid="stForm"] { padding: 1rem; }
            .auth-panel { min-height: auto; padding: 1.6rem; }
            .auth-panel h2 { font-size: 2rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _show_auth_intro(is_signup):
    """Show the account page's brand and matching feature panel."""
    title = (
        'Make a <span class="serif grad">stronger</span> first impression.'
        if is_signup
        else 'Your next interview <span class="serif grad">starts here.</span>'
    )
    detail = (
        "Create your free account and start practising with an AI interviewer built around your resume."
        if is_signup
        else "Sign in to keep practising with questions tailored to your role and resume."
    )
    st.markdown(
        f"""
        <div class="auth-brand"><span class="brand-mark">{BRAND_SVG}</span>InterviewPilot</div>
        <div class="auth-panel">
            <span class="auth-eyebrow"><i></i>AI-powered mock interviews</span>
            <h2>{title}</h2>
            <p>{detail}</p>
            <ul class="auth-list">
                <li><span>✓</span>Personalised questions from your resume</li>
                <li><span>✓</span>Lifelike video or quiet text interviews</li>
                <li><span>✓</span>Instant scorecard and a clear next step</li>
            </ul>
            <div class="auth-quote"><p><b>5 minutes</b> · <b>3 questions</b> · <b>1 personal scorecard</b></p><small>Everything you need to walk into your next interview prepared.</small></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _start_demo():
    """Open the interview directly in guest demo mode."""
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.query_params["demo"] = "1"
    st.rerun()


def _open_view(view):
    """Navigate to the requested account screen."""
    st.query_params.clear()
    st.query_params["view"] = view
    st.rerun()


def _enter_interview(email):
    """Save the authenticated account in this browser session."""
    st.session_state.authenticated_email = email
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.rerun()


def render_login():
    """Render the login form and validate credentials against saved accounts."""
    _apply_auth_styles()
    left, right = st.columns([1, 1], gap="large")
    with left:
        _show_auth_intro(False)
    with right:
        st.title("Welcome back")
        st.caption("Sign in to your InterviewPilot account.")
        with st.form("login_form"):
            email = st.text_input("Email address")
            password = st.text_input(
                "Password", type="password"
            )
            submitted = st.form_submit_button(
                "Log in", type="primary", use_container_width=True
            )
        if submitted:
            try:
                account_email = authenticate_user(email, password)
            except sqlite3.Error:
                st.error("Sign-in is temporarily unavailable. Please try again.")
            else:
                if account_email:
                    _enter_interview(account_email)
                st.error("The email or password is incorrect.")
        if st.button("Create an account", use_container_width=True):
            _open_view("signup")
        if st.button("Try Demo", use_container_width=True):
            _start_demo()
        if st.button("Back to home", key="login_home"):
            st.query_params.clear()
            st.rerun()


def render_signup():
    """Render the account creation form and save a new account."""
    _apply_auth_styles()
    left, right = st.columns([1, 1], gap="large")
    with left:
        _show_auth_intro(True)
    with right:
        st.title("Create your account")
        st.caption("It only takes a moment to get started.")
        with st.form("signup_form"):
            name = st.text_input("Full name")
            email = st.text_input("Email address")
            password = st.text_input(
                "Password (8+ characters)", type="password"
            )
            confirmation = st.text_input(
                "Confirm password", type="password"
            )
            submitted = st.form_submit_button(
                "Create account", type="primary", use_container_width=True
            )
        if submitted:
            if password != confirmation:
                st.error("Your passwords do not match.")
            else:
                try:
                    account_email = register_user(name, email, password)
                except ValueError as error:
                    st.error(str(error))
                except sqlite3.Error:
                    st.error("Account creation is temporarily unavailable. Please try again.")
                else:
                    _enter_interview(account_email)
        if st.button("Already have an account? Log in", use_container_width=True):
            _open_view("login")
        if st.button("Try Demo", use_container_width=True):
            _start_demo()
        if st.button("Back to home", key="signup_home"):
            st.query_params.clear()
            st.rerun()
