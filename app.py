"""Streamlit screens for the AI Interviewer app."""

import html
import time

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from auth import render_login, render_signup
from utils import clean_one_line, read_resume
from landing import render_landing
from theme import BRAND_SVG, apply_base_theme

st.set_page_config(
    page_title="AI Interviewer",
    layout="centered",
)


view = st.query_params.get("view")
if view == "login":
    render_login()
    st.stop()
if view == "signup":
    render_signup()
    st.stop()
if view != "interview":
    render_landing()
    st.stop()
if (
    st.query_params.get("demo") != "1"
    and not st.session_state.get("authenticated_email")
):
    render_login()
    st.stop()

PRIYA_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1">
<stop stop-color="#3b82f6"/><stop offset="1" stop-color="#1d4ed8"/></linearGradient></defs>
<circle cx="48" cy="48" r="48" fill="url(#pg)"/>
<text x="48" y="62" text-anchor="middle" font-family="Manrope, Arial, sans-serif" font-size="42"
      font-weight="800" fill="#fff">P</text>
</svg>"""
USER_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="48" fill="#eff6ff"/>
<circle cx="48" cy="34" r="14" fill="none" stroke="#2563eb" stroke-width="5"/>
<path d="M20 82c2-16 13-25 28-25s26 9 28 25" fill="none"
      stroke="#2563eb" stroke-width="5" stroke-linecap="round"/>
</svg>"""


def apply_dashboard_styles():
    # Dark luxury look: the interview is one glass card floating on a glowing background.
    apply_base_theme()
    st.markdown(
        """
        <style>
        :root { --card-w: 640px; --gutter: 30px; }
        [data-testid="stMainBlockContainer"] {
            position: relative; z-index: 1; max-width: var(--card-w); margin: var(--gutter) auto 0;
            min-height: calc(100vh - var(--gutter) - 118px); padding: 0 24px 1.2rem;
            border-radius: 24px 24px 0 0; border: 1px solid var(--line2); border-bottom: 0;
            background: linear-gradient(180deg, rgba(16,16,28,.94), rgba(10,10,18,.94));
            box-shadow: 0 0 0 1px rgba(255,255,255,.02) inset, 0 -20px 80px -40px rgba(139,92,246,.55);
        }
        [data-testid="stMainBlockContainer"]::before {
            content: ""; position: absolute; left: 10%; right: 10%; top: -1px; height: 1px;
            background: linear-gradient(90deg, transparent, rgba(196,181,253,.8), rgba(34,211,238,.6), transparent);
        }
        [data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] { gap: .7rem; }

        /* Card header */
        .st-key-cardhead { position: sticky; top: 0; z-index: 5; margin: 0 -24px 14px !important; padding: 20px 24px !important; min-height: 84px !important; box-sizing: border-box; }
        .st-key-cardhead > div { padding: 0 !important; margin: 0 !important; }
        .st-key-cardhead::before { content: ""; position: absolute; z-index: -1; inset: 0; width: calc(100% + 48px);
            background: rgba(12,12,20,.97); border-bottom: 1px solid var(--line); border-radius: 24px 24px 0 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] p { margin: 0; }
        .st-key-cardhead [data-testid="stVerticalBlock"] { gap: .45rem; }
        .st-key-cardhead button { min-height: 32px; font-size: 12.5px; border-radius: 10px; }
        .card-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
        .brand strong { display: block; color: var(--text); font-size: 15px; font-weight: 600; letter-spacing: -.2px; line-height: 1.15; }
        .brand small { display: flex; align-items: center; gap: 7px; margin-top: 4px; color: var(--muted); font-size: 10.5px; font-weight: 600; letter-spacing: .12em; }
        .brand small i { width: 7px; height: 7px; border-radius: 50%; background: #22c55e; box-shadow: 0 0 10px #22c55e; animation: blink 2s ease-in-out infinite; }
        @keyframes blink { 50% { opacity: .35; } }
        .chip { display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 13px 0 6px; border-radius: 999px;
                border: 1px solid var(--line2); background: rgba(255,255,255,.04); color: #d4d4dd; font-size: 12px; font-weight: 500;
                white-space: nowrap; max-width: 250px; overflow: hidden; text-overflow: ellipsis; }
        .chip span { display: grid; width: 22px; height: 22px; place-items: center; border-radius: 50%; background: rgba(139,92,246,.2); flex: 0 0 22px; }
        .chip svg { width: 12px; height: 12px; }

        /* Intro + minutes */
        .intro { margin: 4px 0 2px; color: var(--muted); font-size: 14.5px; line-height: 1.6; }
        .intro b { color: var(--text); font-weight: 600; }
        .minutes { display: inline-flex; align-items: center; gap: 8px; margin: 2px 0 12px; padding: 7px 13px; border-radius: 999px;
                   border: 1px solid rgba(34,211,238,.25); background: rgba(34,211,238,.06); color: #a5f3fc; font-size: 12px; font-weight: 500; }
        .minutes b { color: #fff; font-weight: 600; } .minutes svg { width: 13px; height: 13px; }

        /* Chat */
        .msg { display: flex; align-items: flex-end; gap: 11px; margin: 4px 0; animation: rise .45s cubic-bezier(.2,.8,.2,1) both; }
        @keyframes rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
        .msg.me { flex-direction: row-reverse; }
        .av { position: relative; display: grid; flex: 0 0 36px; width: 36px; height: 36px; place-items: center; border-radius: 50%;
              background: conic-gradient(from 0deg, #a78bfa, #22d3ee, #6366f1, #a78bfa); padding: 2px; box-shadow: 0 0 22px -4px rgba(139,92,246,.8); }
        .av b { display: grid; place-items: center; width: 100%; height: 100%; border-radius: 50%; background: #11111d;
                font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; font-size: 19px; color: #e9e5ff; }
        .av.user { background: rgba(255,255,255,.06); border: 1px solid var(--line2); box-shadow: none; padding: 0; }
        .av.user svg { width: 17px; height: 17px; }
        .bubble { max-width: 82%; padding: 11px 15px 12px; border-radius: 18px; border-bottom-left-radius: 6px;
                  background: rgba(255,255,255,.045); border: 1px solid var(--line); color: var(--text); font-size: 14.5px; line-height: 1.6; }
        .msg.me .bubble { border-radius: 18px; border-bottom-right-radius: 6px; color: #fff; font-weight: 500; border: 0;
                  background: var(--btn); box-shadow: 0 10px 26px -8px rgba(139,92,246,.75), inset 0 1px 0 rgba(255,255,255,.2); }
        .who { display: block; margin: 0 0 4px; font-size: 10px; font-weight: 600; letter-spacing: .14em;
               background: var(--grad); -webkit-background-clip: text; background-clip: text; color: transparent; }
        .typing { display: inline-flex; align-items: center; gap: 5px; height: 20px; }
        .typing i { width: 6px; height: 6px; border-radius: 50%; background: #a78bfa; animation: pulse 1.4s ease-in-out infinite; }
        .typing i:nth-child(2) { animation-delay: .2s; } .typing i:nth-child(3) { animation-delay: .4s; }
        @keyframes pulse { 0%, 100% { opacity: .25; transform: scale(.8); } 50% { opacity: 1; transform: scale(1); } }
        [data-testid="stChatMessage"] { background: transparent; border: 0; }

        /* Bottom input */
        [data-testid="stBottom"], [data-testid="stBottom"] > div { background: transparent !important; }
        [data-testid="stBottom"] { padding-bottom: var(--gutter); z-index: 2; }
        [data-testid="stBottomBlockContainer"] { max-width: var(--card-w); margin: 0 auto; padding: 8px 20px 20px;
            background: rgba(10,10,18,.97); border: 1px solid var(--line2); border-top: 0; border-radius: 0 0 24px 24px;
            box-shadow: 0 40px 80px -30px rgba(0,0,0,.9), 0 30px 80px -40px rgba(139,92,246,.5); }
        [data-testid="stChatInput"] { border: 1px solid var(--line2) !important; border-radius: 16px; background: rgba(255,255,255,.04) !important; box-shadow: none; }
        [data-testid="stChatInput"]:focus-within { border-color: rgba(167,139,250,.7) !important; box-shadow: 0 0 0 4px rgba(139,92,246,.15); }
        [data-testid="stChatInput"] > div { background: transparent !important; }
        [data-testid="stChatInput"] textarea { color: var(--text) !important; background: transparent !important; }
        [data-testid="stChatInput"] button { color: #fff !important; background: var(--btn) !important; border-radius: 11px; border: 0; }

        /* Uploader */
        [data-testid="stFileUploader"] { margin-top: 18px; }
        [data-testid="stFileUploader"] section, [data-testid="stFileUploaderDropzone"] {
            border: 1.5px dashed rgba(167,139,250,.4) !important; border-radius: 16px; background: rgba(139,92,246,.05) !important; padding: 1.1rem; transition: border-color .2s, background .2s; }
        [data-testid="stFileUploader"] section:hover { border-color: rgba(167,139,250,.8) !important; background: rgba(139,92,246,.09) !important; }
        [data-testid="stFileUploader"] section * { color: var(--text); }
        [data-testid="stFileUploader"] section small, [data-testid="stFileUploader"] section span { color: var(--muted); }
        [data-testid="stFileUploaderFile"] * { color: var(--text); }
        .st-key-resume_continue { margin-top: 6px; }

        /* Choose */
        .st-key-choose { margin-top: 18px; }
        .st-key-choose [data-testid="stHorizontalBlock"] { gap: 14px; align-items: stretch; }
        .st-key-choose [data-testid="stColumn"] { padding: 16px; border-radius: 18px; border: 1px solid var(--line); background: rgba(255,255,255,.025); }
        .st-key-choose [data-testid="stColumn"]:first-child { border-color: rgba(167,139,250,.35); background: linear-gradient(160deg, rgba(139,92,246,.14), rgba(255,255,255,.02)); }
        .mode-title { display: flex; align-items: center; gap: 10px; margin-bottom: 4px; font-size: 15px; font-weight: 600; color: var(--text); }
        .mode-title span { display: grid; place-items: center; width: 30px; height: 30px; border-radius: 9px; background: rgba(139,92,246,.18); border: 1px solid rgba(167,139,250,.3); }
        .mode-title svg { width: 15px; height: 15px; }

        /* Page titles inside wide screens */
        .page-title { margin: 6px 0 4px; font-size: 32px; font-weight: 600; letter-spacing: -1.2px; line-height: 1.1; color: var(--text); }
        .page-sub { margin: 0 0 10px; color: var(--muted); font-size: 14.5px; line-height: 1.6; }
        .q-label { display: flex; align-items: center; gap: 10px; margin: 18px 0 8px; font-size: 15.5px; font-weight: 500; color: var(--text); line-height: 1.5; }
        .q-label span { flex: 0 0 auto; padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 600; letter-spacing: .08em; color: #c4b5fd;
                        background: rgba(139,92,246,.14); border: 1px solid rgba(167,139,250,.3); }
        .video-frame { border-radius: 20px; padding: 1px; background: linear-gradient(140deg, rgba(196,181,253,.7), rgba(34,211,238,.35) 50%, rgba(99,102,241,.6));
                       box-shadow: 0 30px 80px -30px rgba(139,92,246,.7); }

        /* Scorecard */
        .score-hero { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 14px 0 8px; }
        .score-tile { position: relative; overflow: hidden; display: flex; align-items: center; gap: 20px; padding: 22px; border-radius: 20px;
                      border: 1px solid var(--line2); background: linear-gradient(160deg, rgba(139,92,246,.14), rgba(255,255,255,.02)); }
        .score-tile.alt { background: linear-gradient(160deg, rgba(34,211,238,.1), rgba(255,255,255,.02)); }
        .ring { --p: 0; flex: 0 0 96px; width: 96px; height: 96px; border-radius: 50%; display: grid; place-items: center;
                background: conic-gradient(#a78bfa 0%, #22d3ee calc(var(--p) * 1%), rgba(255,255,255,.07) 0);
                box-shadow: 0 0 40px -6px rgba(139,92,246,.7); }
        .ring span { width: 78px; height: 78px; border-radius: 50%; display: grid; place-items: center; background: #0d0d17;
                     font-size: 26px; font-weight: 600; letter-spacing: -1px; color: var(--text); }
        .score-tile small { display: block; color: var(--muted); font-size: 11.5px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; }
        .score-tile strong { display: block; margin-top: 6px; font-size: 17px; font-weight: 600; color: var(--text); }
        .score-tile p { margin: 4px 0 0; color: var(--muted); font-size: 13px; line-height: 1.5; }
        .sec-title { margin: 26px 0 10px; font-size: 12px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: #a5b4fc; }
        .tags { display: flex; flex-wrap: wrap; gap: 8px; }
        .tags span { padding: 7px 13px; border-radius: 999px; font-size: 13px; font-weight: 500; color: #ddd6fe;
                     background: rgba(139,92,246,.12); border: 1px solid rgba(167,139,250,.3); }
        .project { padding: 20px 22px; border-radius: 18px; border: 1px solid rgba(167,139,250,.35);
                   background: linear-gradient(140deg, rgba(139,92,246,.18), rgba(34,211,238,.06)); color: #e4e4ea; font-size: 14.5px; line-height: 1.7; }
        .qscore { display: inline-block; margin-left: 6px; }
        [data-testid="stExpander"], [data-testid="stExpander"] details { border: 1px solid var(--line2) !important; border-radius: 16px !important; background: rgba(255,255,255,.025) !important; }
        [data-testid="stExpander"] summary { padding: .85rem 1rem; font-weight: 500; color: var(--text); }
        [data-testid="stExpander"] summary:hover { color: #fff; }
        [data-testid="stExpander"] summary svg { fill: #a78bfa; color: #a78bfa; }
        .bar { height: 5px; border-radius: 5px; background: rgba(255,255,255,.07); overflow: hidden; margin: 2px 0 12px; }
        .bar i { display: block; height: 100%; border-radius: 5px; background: var(--grad); }
        .fb-label { margin: 8px 0 4px; font-size: 11px; font-weight: 600; letter-spacing: .12em; color: var(--dim); text-transform: uppercase; }
        .fb-text { color: #e4e4ea; font-size: 14px; line-height: 1.65; }
        .fb-list { margin: 0; padding-left: 1.1rem; color: #e4e4ea; font-size: 14px; line-height: 1.7; }

        @media (max-width: 640px) {
            :root { --gutter: 0px; }
            [data-testid="stMainBlockContainer"] { max-width: 100%; border-radius: 0; border: 0; }
            [data-testid="stBottomBlockContainer"] { padding-bottom: 14px; border-radius: 0; border: 0; }
            .score-hero { grid-template-columns: 1fr; }
            .page-title { font-size: 26px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.session_state.get("step") in ("video", "text", "scorecard"):
        st.markdown("<style>:root { --card-w: 980px; }</style>", unsafe_allow_html=True)


def clear_session():
    # Return every saved value to a fresh Screen 1 state.
    account_email = st.session_state.get("authenticated_email")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    if account_email:
        st.session_state.authenticated_email = account_email
    st.session_state.step = "name"
    st.session_state.chat = [
        {
            "who": "assistant",
            "text": "Hi! What's your name?",
            "typing_pending": True,
        }
    ]
    st.session_state.minutes_left = None
    st.session_state.minutes_checked = False


def initialise_session():
    # Fill session defaults only when this browser tab is first opened.
    if "step" not in st.session_state:
        clear_session()


def show_topbar():
    # Card header: brand on the left, account chip on the right, actions in the same strip.
    account_email = st.session_state.get("authenticated_email")
    with st.container(key="cardhead"):
        st.markdown(
            f"""
            <div class="card-head">
                <div class="brand">
                    <span class="brand-mark">{BRAND_SVG}</span>
                    <span><strong>AI Interviewer</strong><small><i></i>PRIYA IS ONLINE</small></span>
                </div>
                <div class="chip"><span>
                    <svg viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" stroke-linecap="round">
                        <circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg></span>{html.escape(account_email or "Guest demo")}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if account_email:
            _, logout = st.columns([3.9, 1])
            with logout:
                if st.button("Log out", use_container_width=True, key="topbar_logout"):
                    clear_session()
                    st.session_state.pop("authenticated_email", None)
                    st.query_params.clear()
                    st.query_params["view"] = "login"
                    st.rerun()


def show_hero():
    # Short intro line inside the card.
    st.markdown(
        '<p class="intro">Practise a real interview with a lifelike <b>AI video interviewer</b>. '
        'It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )


USER_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" stroke-linecap="round">'
    '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg>'
)


def priya_html(body):
    # One Priya bubble: glowing monogram avatar, name line, then the message body.
    return (
        '<div class="msg ai"><div class="av"><b>P</b></div><div class="bubble">'
        '<span class="who">PRIYA · AI INTERVIEWER</span>' + body + "</div></div>"
    )


def user_html(text):
    # One user bubble on the right with the user icon.
    return (
        '<div class="msg me"><div class="av user">' + USER_ICON + "</div>"
        '<div class="bubble">' + html.escape(text) + "</div></div>"
    )


def show_priya_message(text, animate=True):
    # Show typing dots for a moment before a newly sent message.
    slot = st.empty()
    if animate:
        slot.markdown(
            priya_html('<span class="typing"><i></i><i></i><i></i></span>'),
            unsafe_allow_html=True,
        )
        time.sleep(1.4)
    slot.markdown(priya_html(html.escape(text)), unsafe_allow_html=True)


def check_free_minutes():
    # Check Beyond Presence once and keep the result for this session.
    if not st.session_state.get("minutes_checked", False):
        with st.spinner("Checking free avatar minutes..."):
            st.session_state.minutes_left = get_minutes_left()
        st.session_state.minutes_checked = True


def show_minutes():
    # Show a number, unknown, or the low-minutes warning.
    minutes = st.session_state.get("minutes_left")
    shown = int(minutes) if isinstance(minutes, (int, float)) else "unknown"
    st.markdown(
        f"""
        <div class="minutes"><svg viewBox="0 0 24 24" fill="none" stroke="#67e8f9" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
        Free avatar minutes left this month: <b>{shown}</b></div>
        """,
        unsafe_allow_html=True,
    )
    if isinstance(minutes, (int, float)) and int(minutes) < 2:
        st.warning(
            "The free avatar minutes for this month are used up. "
            "You can still practise in Text mode."
        )


def show_chat():
    # Display chat history in the order it was added.
    for message in st.session_state.chat:
        if message["who"] == "assistant":
            animate = message.pop("typing_pending", False)
            show_priya_message(message["text"], animate=animate)
        elif message["who"] == "user":
            st.markdown(user_html(message["text"]), unsafe_allow_html=True)
        else:
            st.chat_message(message["who"]).write(message["text"])


def show_name_screen():
    # Collect the user's name and begin the interview.
    show_hero()
    check_free_minutes()
    show_minutes()
    show_chat()
    submitted = st.chat_input("Type your name and press Enter")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type your name so I know what to call you.")
            return
        st.session_state.name = clean_one_line(submitted, 40)
        st.session_state.chat.append({"who": "user", "text": st.session_state.name})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": (
                    f"Nice to meet you, {st.session_state.name}! "
                    "Which role are you applying for?"
                ),
                "typing_pending": True,
            }
        )
        st.session_state.step = "role"
        st.rerun()


def show_role_screen():
    # Collect the role while keeping earlier chat messages visible.
    show_hero()
    show_minutes()
    show_chat()
    st.caption("For example: AI Engineer, Software Developer")
    submitted = st.chat_input("Type the role, for example AI Engineer")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type the role you are applying for.")
            return
        st.session_state.role = clean_one_line(submitted, 60)
        st.session_state.chat.append({"who": "user", "text": st.session_state.role})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "Great. Please upload your resume as a PDF.",
                "typing_pending": True,
            }
        )
        st.session_state.step = "resume"
        st.rerun()


def show_resume_screen():
    # Read the PDF and ask Groq to prepare three questions.
    show_hero()
    show_minutes()
    show_chat()
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    if st.button("Continue", disabled=uploaded is None, key="resume_continue"):
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state.resume_text = resume_text
        except Exception as error:
            st.error(str(error))
            return
        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(st.session_state.role, resume_text)
        except Exception as error:
            st.error(str(error))
            st.button("Try again", key="try_questions")
            return
        st.session_state.questions = questions
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": f"Your 3 questions are ready, {st.session_state.name}.",
            }
        )
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "How would you like to take the interview?",
                "typing_pending": True,
            }
        )
        st.session_state.step = "choose"
        st.rerun()
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )


def show_choose_screen():
    # Let the user choose the video or text interview mode.
    show_chat()
    choose = st.container(key="choose")
    with choose:
        left, right = st.columns(2)
    minutes = st.session_state.get("minutes_left")
    blocked = isinstance(minutes, int) and minutes < 2
    with left:
        st.markdown(
            '<div class="mode-title"><span><svg viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" '
            'stroke-linejoin="round"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/></svg>'
            '</span>Video interview</div>',
            unsafe_allow_html=True,
        )
        video_clicked = st.button(
            "Start video interview",
            type="primary",
            disabled=blocked,
            use_container_width=True,
        )
        st.caption(
            "Uses up to 3 free avatar minutes. "
            "Allow your microphone when the browser asks."
        )
        if blocked:
            st.warning(
                "The free avatar minutes for this month are used up. "
                "You can still practise in Text mode."
            )
    with right:
        st.markdown(
            '<div class="mode-title"><span><svg viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h14v12H9l-4 4V4Z"/><path d="M9 8h6M9 12h4"/></svg>'
            '</span>Text interview</div>',
            unsafe_allow_html=True,
        )
        text_clicked = st.button(
            "Use text mode",
            use_container_width=True,
        )
        st.caption("Same 3 questions, but you type your answers.")
    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
        except Exception as error:
            st.error(str(error))
            return
        st.session_state.agent_id = agent_id
        st.session_state.mode = "video"
        st.session_state.step = "video"
        st.rerun()
    if text_clicked:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()


def show_video_screen():
    # Embed the selected interviewer and offer a direct link.
    name = html.escape(st.session_state.name)
    st.markdown(
        f'<div class="page-title">Your interview, <span class="serif grad">{name}</span></div>'
        '<p class="page-sub">Allow your microphone when your browser asks. '
        "The interviewer will greet you and ask 2 short questions, one at a time. "
        "Speak your answer, then wait for the next question. "
        "The interview lasts about two minutes and ends by itself after at most 3 minutes.</p>",
        unsafe_allow_html=True,
    )
    agent_id = st.session_state.agent_id
    frame = (
        '<div style="border-radius:20px;padding:1px;background:linear-gradient(140deg,rgba(196,181,253,.7),'
        'rgba(34,211,238,.35) 50%,rgba(99,102,241,.6));">'
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="display:block;width:100%; height:600px; border:none; border-radius:19px; background:#0b0b14;"></iframe></div>'
    )
    components.html(frame, height=612)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state.step = "scoring"
        st.rerun()


def show_text_screen():
    # Collect each answer in a text box.
    role = html.escape(st.session_state.role)
    st.markdown(
        f'<div class="page-title">Text interview · <span class="serif grad">{role}</span></div>'
        '<p class="page-sub">Answer each question in a few sentences. Specific examples score highest.</p>',
        unsafe_allow_html=True,
    )
    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(
            f'<div class="q-label"><span>Q{index + 1} / 3</span>{html.escape(question)}</div>',
            unsafe_allow_html=True,
        )
        answers.append(
            st.text_area(
                f"Answer {index + 1}",
                height=150,
                placeholder="Type your answer here",
                label_visibility="collapsed",
                key=f"text_answer_{index}",
            )
        )
    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [answer.strip() for answer in answers]
        st.session_state.step = "scoring"
        st.rerun()


def build_text_conversation():
    # Convert text answers into the format sent to the Groq scorer.
    lines = []
    for index, (question, answer) in enumerate(
        zip(st.session_state.questions, st.session_state.answers)
    ):
        lines.append(f"Question {index + 1}: {question}")
        lines.append(f"Answer {index + 1}: {answer}")
    return "\n".join(lines)


def show_scoring_screen():
    # Fetch a video transcript when needed, then score both modes.
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state.agent_id)
            st.session_state.conversation_text = conversation
        except Exception as error:
            st.error(str(error))
            left, right = st.columns(2)
            with left:
                if st.button("Try again"):
                    st.rerun()
            with right:
                if "I didn't hear" in str(error):
                    if st.button("Try the video interview again"):
                        st.session_state.step = "choose"
                        st.rerun()
                elif st.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            if "I didn't hear" not in str(error):
                if st.button("Use text mode", key="score_text_fallback"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            return
    else:
        conversation = build_text_conversation()
    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                conversation,
            )
    except Exception as error:
        st.error(str(error))
        if st.button("Try again", key="try_scoring"):
            st.rerun()
        return
    st.session_state.result = result
    st.session_state.step = "scorecard"
    st.rerun()


def show_scorecard_screen():
    # Display the saved scorecard and offer a fresh interview.
    result = st.session_state.result
    name = html.escape(st.session_state.name)
    role = html.escape(st.session_state.role)
    score = result["interview_score"]
    fit = result["resume_fit_percent"]
    if score >= 75:
        verdict = "Strong performance. You're close to interview-ready."
    elif score >= 50:
        verdict = "Solid base. A few sharper examples will lift you."
    else:
        verdict = "Good start. Use the feedback below to level up."
    st.markdown(
        f"""
        <div class="page-title">Your <span class="serif grad">scorecard</span></div>
        <p class="page-sub">{name} · {role}</p>
        <div class="score-hero">
            <div class="score-tile">
                <div class="ring" style="--p:{score}"><span>{score}</span></div>
                <div><small>Interview score</small><strong>{score} / 100</strong><p>{verdict}</p></div>
            </div>
            <div class="score-tile alt">
                <div class="ring" style="--p:{fit}"><span>{fit}%</span></div>
                <div><small>Resume fit</small><strong>{fit}% match</strong><p>How well your resume fits this role.</p></div>
            </div>
        </div>
        <div class="sec-title">Question by question</div>
        """,
        unsafe_allow_html=True,
    )
    for index, answer in enumerate(result["answers"]):
        title = f"Q{index + 1} · {answer['question']}  —  {answer['score']}/10"
        with st.expander(title):
            missing = answer["missing"]
            missing_html = (
                '<ul class="fb-list">'
                + "".join(f"<li>{html.escape(point)}</li>" for point in missing)
                + "</ul>"
                if missing
                else '<div class="fb-text">Nothing important was missing.</div>'
            )
            st.markdown(
                f'<div class="bar"><i style="width:{answer["score"] * 10}%"></i></div>'
                '<div class="fb-label">What you said</div>'
                f'<div class="fb-text">{html.escape(answer["summary"])}</div>'
                '<div class="fb-label" style="margin-top:14px">What was missing</div>'
                + missing_html,
                unsafe_allow_html=True,
            )
    skills = "".join(f"<span>{html.escape(skill)}</span>" for skill in result["missing_skills"])
    st.markdown(
        f"""
        <div class="sec-title">Skills missing from your resume</div>
        <div class="tags">{skills}</div>
        <div class="sec-title">One project to add to your resume</div>
        <div class="project">{html.escape(result["project_idea"])}</div>
        <div style="height:14px"></div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Start a new interview", type="primary"):
        clear_session()
        st.rerun()


initialise_session()
apply_dashboard_styles()
show_topbar()

if st.session_state.step == "name":
    show_name_screen()
elif st.session_state.step == "role":
    show_role_screen()
elif st.session_state.step == "resume":
    show_resume_screen()
elif st.session_state.step == "choose":
    show_choose_screen()
elif st.session_state.step == "video":
    show_video_screen()
elif st.session_state.step == "text":
    show_text_screen()
elif st.session_state.step == "scoring":
    show_scoring_screen()
elif st.session_state.step == "scorecard":
    show_scorecard_screen()
