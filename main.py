"""Best AI Shorts Formula - Lock Hook, Caption & Retention (Luis, make.fun).

Writes the exact formula text to /output/entry.txt (UTF-8, no trailing
newline). Stdlib only; paths resolved via __file__.
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

TEXT = (
    "0-2s black 03:30 ping; whisper I woke up richer. I don't know why yet. "
    "CAPS line Mono top; TIMES green/red,$ white "
    "2-8 06:00 alarm+balance, 02:00/03:30/05:00; 8-14 miss; "
    "14-24 now=start+3-1; 24-30 06:00: hold? "
    "GPT+Kokoro+whisper+ffmpeg 9:16 30fps 1080x1920 "
    "Q=next hook; ledger pin"
)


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
