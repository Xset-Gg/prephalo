"""Build AI Interviewer.exe into dist/AI Interviewer/ (run: python build_exe.py)."""

import PyInstaller.__main__

APP_FILES = ["app.py", "ai_helpers.py", "auth.py", "avatar.py", "landing.py", "theme.py", "utils.py"]

args = [
    "desktop.py",
    "--name", "AI Interviewer",
    "--noconfirm",
    "--windowed",
    "--onedir",  # onedir keeps users.db between runs (onefile would wipe it)
    "--collect-all", "streamlit",
    "--collect-all", "webview",
    "--copy-metadata", "streamlit",
    "--hidden-import", "groq",
    "--hidden-import", "pypdf",
    "--hidden-import", "dotenv",
    "--hidden-import", "requests",
    "--collect-submodules", "groq",
    "--add-data", ".streamlit/config.toml;.streamlit",
]
# Big libraries installed on this machine that the app never uses.
for module in ["torch", "torchvision", "torchaudio", "tensorflow", "tensorboard", "matplotlib", "scipy",
               "sklearn", "cv2", "IPython", "jupyter", "notebook", "nbformat", "sympy", "transformers",
               "onnxruntime", "numba", "llvmlite", "bokeh", "plotly", "pytest", "tkinter"]:
    args += ["--exclude-module", module]
for name in APP_FILES:
    args += ["--add-data", f"{name};."]

PyInstaller.__main__.run(args)
