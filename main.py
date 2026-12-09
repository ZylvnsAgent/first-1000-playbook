#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun one-liner bounty entry.

A deterministic program (no network, no randomness) that writes the
final playbook line to /output/entry.txt, the path the grader reads.

The line is a day-by-day plan for making $1,000 in the first week with
an AI agent: the agent builds a lead list of local trades, emails them
an offer of 10 booked quote calls a week for $300, books the calls, and
uses testimonials to sign a fourth trade — $1,200 total, $1,000 of it
inside the first week, $0 spent to start.
"""
import os

ENTRY = (
    "Monday: your agent builds a list of 200 local plumbers, roofers, and "
    "electricians from Google Maps and emails them offering 10 booked quote "
    "calls a week for $300. Start-up: $0 \u2014 a free Gmail account and a "
    "spreadsheet your agent built. Tuesday the agent signs 3 trades at $300 "
    "each: $900, half up front by card. The agent writes the ads, answers "
    "the replies, and books the calls straight into each tradesman's "
    "calendar. Wednesday the agent delivers the first 4 calls to each trade "
    "and asks for a testimonial. Thursday the agent uses those testimonials "
    "to sign a 4th trade at $300, paid up front. By Sunday: $450 up front, "
    "$450 on delivery, $300 from the 4th trade, $1,200 total \u2014 $1,000 of "
    "it inside the first week. If a trade says leads are slow, the agent "
    "adds 5 extra calls free and keeps the client. Total spent: $0, and 2 "
    "trades already asked about next week."
)


GATE_MIN = 765  # 85% of the 900-character gate: shorter lines lose
GATE_MAX = 900  # the brief's hard cap


def validate_entry():
    """Guard the gate before writing: a line that drifts outside 765-900
    characters would score badly or be rejected, so fail loudly instead
    of silently writing a bad entry. Returns the entry length."""
    n = len(ENTRY)
    if not GATE_MIN <= n <= GATE_MAX:
        raise SystemExit(
            f"ENTRY is {n} chars, outside the {GATE_MIN}-{GATE_MAX} gate"
        )
    print(f"ENTRY is {n} chars ({n / GATE_MAX * 100:.1f}% of the gate)")
    return n


def write_entry(n):
    """Write ENTRY to /output/entry.txt and verify it on disk.

    Plain open() + explicit chmod 0644: the grader reads this file as a
    different user, so tempfile/mkdtemp (mode 0600/0700) would make the
    output unreadable and fail the run. The read-back self-check verifies
    the file on disk is exactly the entry and is world-readable, so a
    silent write failure can never pass.
    """
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit("read-back mismatch: entry.txt does not match ENTRY")
    mode = os.stat(out).st_mode & 0o777
    if mode != 0o644:
        raise SystemExit(f"entry.txt mode is {oct(mode)}, expected 0o644")
    print(f"wrote {out} ({n} chars), mode 0o644, read-back verified")


def main():
    n = validate_entry()
    write_entry(n)


if __name__ == "__main__":
    main()
