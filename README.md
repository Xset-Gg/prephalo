# InterviewPilot

Practise a real job interview with an AI video interviewer, for free.

You enter your name and the role you want, then upload your resume as a PDF. The AI writes interview questions based on your resume. A realistic AI video interviewer asks them out loud and listens to your spoken answers, or you can type your answers in **text mode**. At the end you get a **scorecard**:

- an interview score out of 100
- how well your resume fits the role
- the skills you are missing
- a project idea to add to your resume

---

## What we used

| Part | Tool | What it does |
|---|---|---|
| Web app | [Streamlit](https://streamlit.io) (Python) | The pages, buttons, chat and file upload |
| AI brain | [Groq](https://groq.com), model `openai/gpt-oss-120b` | Writes the questions and scores the interview |
| Video interviewer | [Beyond Presence](https://www.beyondpresence.ai) | The talking AI avatar that runs the interview |
| Resume reading | [pypdf](https://pypi.org/project/pypdf/) | Pulls the text out of the uploaded PDF |
| Accounts | SQLite (built into Python) | Sign up / log in; passwords are stored salted and hashed |
| Desktop app (optional) | [pywebview](https://pywebview.flowrl.com) + [PyInstaller](https://pyinstaller.org) | Packs everything into a Windows `.exe` |

## Project files

| File | What it contains |
|---|---|
| `app.py` | The main app: every screen of the interview |
| `landing.py` | The landing (home) page |
| `auth.py` | Sign up, log in and the guest demo |
| `ai_helpers.py` | The calls to Groq: making the questions and scoring |
| `avatar.py` | The calls to Beyond Presence: creating the video interviewer and fetching the transcript |
| `utils.py` | Reading the resume PDF and loading the API keys |
| `theme.py` | Colours and styling |
| `desktop.py`, `build_exe.py` | Optional: run or build the app as a Windows desktop program |
| `PRD.md` | The full product plan the app was built from |
| `.env.example` | A template for your secret keys |

---

## How to run it on your computer

### 1. Install Python
Install **Python 3.10 or newer** from https://www.python.org/downloads/.
On Windows, tick **"Add Python to PATH"** during installation.

### 2. Download this project
```
git clone https://github.com/Xset-Gg/interview-pilot.git
cd interview-pilot
```
(Or click the green **Code** button on GitHub, then **Download ZIP**, and unzip it.)

### 3. Install the libraries
```
pip install -r requirements.txt
```

### 4. Get your API keys (both have free tiers)

| Key | Where to get it |
|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys : sign up, click **Create API Key**, and copy it (it starts with `gsk_`) |
| `BEY_API_KEY` | https://www.beyondpresence.ai : sign up, open **API Keys** in your dashboard, and create one (it starts with `sk-`) |

### 5. Put your keys in a `.env` file
Copy `.env.example` to a new file called `.env` in the same folder:
```
copy .env.example .env        (Windows)
cp .env.example .env          (Mac / Linux)
```
Open `.env` and replace the placeholder text with your real keys:
```
GROQ_API_KEY="gsk_your_real_key"
BEY_API_KEY="sk-your_real_key"
```

### 6. Start the app
```
python -m streamlit run app.py
```
Your browser opens at **http://localhost:8501**. To stop the app, press `Ctrl + C` in the terminal.

> No Beyond Presence key, or no free avatar minutes left? The app still works in **text mode**. Only the Groq key is required.

---

## Keep your keys safe

- **Never upload your `.env` file.** It is listed in `.gitignore`, so Git skips it automatically.
- `users.db` (the account database) is also ignored and never uploaded.
- If a key is ever exposed, delete it straight away on the Groq or Beyond Presence website and create a new one.

## Put it online for free (Streamlit Community Cloud)

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app**, choose this repository, and set the main file to `app.py`.
3. Open **Advanced settings → Secrets** and paste your keys:
   ```
   GROQ_API_KEY = "gsk_your_real_key"
   BEY_API_KEY = "sk-your_real_key"
   ```
4. Click **Deploy**. The app reads keys from `.env` locally and from Streamlit Secrets online.

## Optional: build a Windows desktop app

```
pip install pywebview pyinstaller
python build_exe.py
```
The program is built in `dist/InterviewPilot/`. Put your `.env` file next to `InterviewPilot.exe`; the keys are never packed inside the program.

---

## How it was built

1. A product plan (`PRD.md`) described every screen, every error message and every API call in plain English.
2. The app was written in Python with Streamlit, kept simple on purpose: plain functions, no classes, and a comment above every step.
3. Groq runs the AI that writes questions tailored to the resume and grades the answers. It returns structured JSON, so the scorecard is always complete.
4. Beyond Presence creates a fresh AI video interviewer ("Adan") for each interview, gives it the questions, and the app fetches the transcript afterwards to score it.
5. Sign up and log in were added with a local SQLite database, along with a styled landing page and a Windows desktop build.
