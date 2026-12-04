"""CyberAware Windows bootstrap: genuine model, dependency checks and persistent diagnostic log."""
from __future__ import annotations

import datetime
import importlib.util
import os
import subprocess
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "cyberaware_launch_log.txt"
DEPENDENCIES = ("streamlit", "catboost", "pandas", "numpy", "plotly", "PIL")


def announce(message: str) -> None:
    print(message, flush=True)
    with LOG.open("a", encoding="utf-8", errors="replace") as fh:
        fh.write(message + "\n")


def run_and_tee(cmd: list[str], context: str) -> int:
    announce("\n" + context)
    announce("Command: " + " ".join(cmd))
    try:
        process = subprocess.Popen(
            cmd,
            cwd=str(ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            bufsize=1,
        )
        assert process.stdout is not None
        for line in process.stdout:
            sys.stdout.write(line)
            sys.stdout.flush()
            with LOG.open("a", encoding="utf-8", errors="replace") as fh:
                fh.write(line)
        return process.wait()
    except KeyboardInterrupt:
        announce("Stopped by user (Ctrl+C).")
        try:
            process.terminate()
        except Exception:
            pass
        return 130
    except BaseException as exc:
        announce(f"Cannot execute {context}: {exc!r}")
        announce(traceback.format_exc())
        return 1


def missing_modules() -> list[str]:
    return [name for name in DEPENDENCIES if importlib.util.find_spec(name) is None]


def main() -> int:
    LOG.write_text(
        "CyberAware V5.2 launch log\n" + datetime.datetime.now().isoformat() + "\n",
        encoding="utf-8",
    )
    announce("=" * 57)
    announce("CyberAware Insight Lab - Windows start-up check")
    announce("=" * 57)
    announce("Python: " + sys.version.replace("\n", " "))
    announce("Python executable: " + sys.executable)
    announce("Working directory: " + str(ROOT))
    announce("Log file: " + str(LOG))
    if sys.version_info < (3, 10):
        announce("ERROR: Python 3.10 or newer is required.")
        return 2
    for relative in (
        "app.py", "requirements.txt", "ca_engine.py",
        "models/CatBoost_RO1_Selected_19Predictors.cbm",
    ):
        if not (ROOT / relative).is_file():
            announce("ERROR: Missing file: " + relative)
            announce("Extract ALL files from the ZIP, not just the BAT.")
            return 3

    missing = missing_modules()
    if missing:
        announce("Some required packages are missing: " + ", ".join(missing))
        announce("Installing dependencies from requirements.txt...")
        rc = run_and_tee(
            [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-r", "requirements.txt"],
            "Package installation",
        )
        if rc:
            announce("ERROR: Dependency installation failed. Check the messages above.")
            announce("If pip reports wheel / Python-version incompatibility, tell ChatGPT the exact error.")
            return rc
    else:
        announce("Required packages were found; skipping installation.")

    rc = run_and_tee(
        [sys.executable, "-c", "import streamlit, catboost, pandas, numpy, plotly, PIL; print('Import check passed')"],
        "Validating imports",
    )
    if rc:
        announce("ERROR: Package import failed. Read its error message above.")
        return rc
    announce("Dependencies OK. Starting the website. The terminal must stay open while the website is running.")
    rc = run_and_tee([sys.executable, "-u", "launch_cyberaware.py"], "Starting the website")
    if rc:
        announce("ERROR: The Streamlit app stopped with exit code " + str(rc))
    else:
        announce("CyberAware closed normally.")
    return rc


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        announce("Launch interrupted.")
        raise SystemExit(130)
    except BaseException:
        with LOG.open("a", encoding="utf-8", errors="replace") as fh:
            traceback.print_exc(file=fh)
        traceback.print_exc()
        raise SystemExit(1)
