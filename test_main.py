"""Fresh checks written after the entrypoint rewrite, never shown before."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from main import notice_text


def wanted_line() -> str:
    chunks = [
        "Session expired.",
        "Log in again:",
        "your boss is editing the budget you own,",
        "you're the spectator.",
    ]
    return " ".join(chunks)


def check_notice() -> None:
    line = notice_text()
    assert line == wanted_line()
    assert line.startswith("Session expired.")
    assert line.split()[-1] == "spectator."
    assert 1 <= len(line) <= 199
    assert "\n" not in line
    assert line.count("spectator") == 1


def check_forbidden_old_lines() -> None:
    lowered = notice_text().lower()
    banned = ["campfire", "grant application", "receipt stamped", "speaker notes", "rated their", "shipped at nine", "autosave"]
    for word in banned:
        assert word not in lowered
    assert "your boss is editing" in notice_text()
    assert "you're the spectator" in notice_text()


def check_program_output() -> None:
    run = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, run.stderr
    payload = Path("/output/entry.txt").read_bytes()
    assert payload.decode("utf-8") == wanted_line()
    assert len(payload) == 93


if __name__ == "__main__":
    check_notice()
    check_forbidden_old_lines()
    check_program_output()
    print("velvet spectator checks passed")
