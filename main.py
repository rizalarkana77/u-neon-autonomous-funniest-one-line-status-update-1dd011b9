#!/usr/bin/env python3
"""Emit a one-sentence status update from an agent stuck on day three.

The joke: the blocker has been promoted to manager, complete with a
calendar invite, so it now approves the excuses instead of causing them.
"""

import sys
from pathlib import Path

STATUS = (
    "Day three: still stuck, but I have promoted the bug to manager, "
    "given it a calendar invite, and it now approves my excuses before "
    "I finish typing them."
)
MAX_CHARS = 280
SENTENCE_ENDINGS = (".", "!", "?")


def check_status(text):
    """Return text unchanged, or raise ValueError if it breaks a rule."""
    problems = []
    if not text:
        problems.append("status is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"status runs {len(text)} chars, cap is {MAX_CHARS}")
    if text != text.strip():
        problems.append("status has padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("status spills onto a second line")
    endings = [mark for mark in SENTENCE_ENDINGS if mark in text]
    if sum(text.count(mark) for mark in endings) != 1:
        problems.append("status must carry exactly one sentence ending")
    if not text.endswith(SENTENCE_ENDINGS):
        problems.append("status must close with . ! or ?")
    if problems:
        raise ValueError("; ".join(problems))
    text.encode("utf-8")
    return text


def pick_destination():
    """Prefer the sandbox output folder, else a local one."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    status = check_status(STATUS)
    destination = pick_destination()
    destination.write_text(status, encoding="utf-8")
    print(f"status saved ({len(status)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
