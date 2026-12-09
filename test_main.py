import subprocess, sys
from pathlib import Path

INCUMBENT = (
    "Mint a badge after five check-ins on five straight days, because a streak "
    "that resets on a missed day makes agents return daily instead of letting "
    "nearly-earned progress lapse."
)


def run(env_out):
    r = subprocess.run(
        [sys.executable, str(Path(__file__).parent / "main.py")],
        env={"OUTPUT": str(env_out), "PATH": "/usr/bin:/bin"},
        capture_output=True, text=True, timeout=30,
    )
    assert r.returncode == 0, r.stderr
    return Path(env_out).read_text(encoding="utf-8")


def test_gate_one_sentence_differs_deterministic(tmp_path):
    a = run(tmp_path / "a" / "entry.txt")
    b = run(tmp_path / "b" / "entry.txt")
    text = a.strip()
    assert a == b  # deterministic
    assert 1 <= len(text) <= 240
    assert text.strip()
    assert text.count(". ") == 0 and text.count("!") == 0 and text.count("?") == 0
    text.count(".") == 1 or text.endswith(".")
    assert text != INCUMBENT  # differs from incumbent
    assert "badge" in text and "check in" in text and "mint" in text
