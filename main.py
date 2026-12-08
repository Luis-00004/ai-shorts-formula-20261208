"""Best AI Shorts Formula - Lock Hook, Caption & Retention (Luis, make.fun).

Writes the exact formula text to /output/entry.txt (UTF-8, no trailing
newline). Stdlib only; paths resolved via __file__.
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# One named segment per lock of the formula; joined with single spaces so
# the final string is exactly the 280-char gate-approved text.
# HOOK — hook template (first 2s): stops the scroll, names the mystery.
HOOK = "0-2s black 03:30 ping; whisper I woke up richer. I don't know why yet."
# CAPTION — caption system: readable, colour-coded, scannable at a glance.
CAPTION = "CAPS line Mono top; TIMES green/red,$ white"
# BEATS — retention beat map: timed checkpoints that re-hook every few seconds.
BEATS = "2-8 06:00 alarm+balance, 02:00/03:30/05:00; 8-14 miss; 14-24 now=start+3-1; 24-30 06:00: hold?"
# TOOLS — tool chain: free, reproducible pipeline anyone can run.
TOOLS = "GPT+Kokoro+whisper+ffmpeg 9:16 30fps 1080x1920"
# SERIES — loop/retention: open question + ledger pin pulls the next watch.
SERIES = "Q=next hook; ledger pin"

TEXT = " ".join([HOOK, CAPTION, BEATS, TOOLS, SERIES])
assert "  " not in TEXT, "segments must join with exactly one space"


def main():
    assert 1 <= len(TEXT) <= 280, f"entry length {len(TEXT)} out of range"
    data = TEXT.encode("utf-8")
    assert len(data) == len(TEXT), "entry must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"chars: {len(TEXT)}")
    print(f"bytes: {len(data)}")
    print(f"script dir: {SCRIPT_DIR}")


if __name__ == "__main__":
    main()
