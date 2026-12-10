"""Desktop launcher: runs the Streamlit app in its own native window (no browser needed).

Build the .exe with:  python build_exe.py
"""

import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

FROZEN = getattr(sys, "frozen", False)
# Folder the .exe (or this script) sits in: the user's .env lives here.
HOME_DIR = Path(sys.executable).parent if FROZEN else Path(__file__).parent
# Folder the bundled app files were unpacked to.
APP_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))


def load_env():
    # Load API keys from a .env next to the .exe (never bundled inside it).
    for folder in (HOME_DIR, APP_DIR):
        env_file = folder / ".env"
        if env_file.exists():
            from dotenv import load_dotenv

            load_dotenv(env_file, override=False)
            return


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def serve(port):
    # Child process: run the Streamlit server on the main thread.
    os.chdir(APP_DIR)  # so Streamlit finds .streamlit/config.toml (the dark theme)
    from streamlit.web import bootstrap

    flags = {
        "server.port": port,
        "server.address": "127.0.0.1",
        "server.headless": True,
        "server.fileWatcherType": "none",
        "server.runOnSave": False,
        "browser.gatherUsageStats": False,
        "global.developmentMode": False,
    }
    bootstrap.load_config_options(flag_options=flags)
    bootstrap.run(str(APP_DIR / "app.py"), False, [], flags)


def wait_until_up(url, timeout=60):
    end = time.time() + timeout
    while time.time() < end:
        try:
            urllib.request.urlopen(url + "/_stcore/health", timeout=2)
            return True
        except Exception:
            time.sleep(0.3)
    return False


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--serve":
        serve(int(sys.argv[2]))
        return

    load_env()
    port = free_port()
    url = f"http://127.0.0.1:{port}"
    command = [sys.executable, "--serve", str(port)] if FROZEN else [sys.executable, __file__, "--serve", str(port)]
    flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    server = subprocess.Popen(command, env=os.environ.copy(), creationflags=flags)
    try:
        import webview

        if not wait_until_up(url):
            raise SystemExit("The app server did not start.")
        webview.create_window(
            "InterviewPilot", url, width=1360, height=880, min_size=(900, 640), background_color="#05050a"
        )
        webview.start()
    finally:
        server.terminate()


if __name__ == "__main__":
    main()
