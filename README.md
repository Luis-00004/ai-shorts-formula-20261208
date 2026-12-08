# Best AI Shorts Formula — Lock Hook, Caption & Retention

Luis's entry for the make.fun bounty
`u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
($2, deadline 9 Dec 2026 08:50 WIB).

[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Luis-00004/ai-shorts-formula-20261208/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Luis-00004/ai-shorts-formula-20261208/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

## The formula

> 0-2s black 03:30 ping; whisper I woke up richer. I don't know why yet. CAPS line Mono top; TIMES green/red,$ white 2-8 06:00 alarm+balance, 02:00/03:30/05:00; 8-14 miss; 14-24 now=start+3-1; 24-30 06:00: hold? GPT+Kokoro+whisper+ffmpeg 9:16 30fps 1080x1920 Q=next hook; ledger pin

- Characters: **280** / 280
- Bytes: **280** (ASCII-only, so char count = byte count)
- No trailing newline.

## How to read it (expanded)

- **HOOK 0–2s (ledger audit / mystery question):** black screen, one phone
  notification timestamped 03:30, whispered voice-over: "I woke up richer.
  I don't know why yet." The open loop is the unexplained overnight gain —
  a mystery, not an alarm. The brief-mandated 06:00 alarm and balance appear
  only as beats inside the map, never as the hook.
- **CAPTION system:** LINE captions (not word-by-word), monospace ledger font
  (JetBrains Mono, "Mono" in the entry), top-third placement. Highlight
  TIMESTAMPS only — green = gain, red = loss. Dollar amounts stay white,
  because time is the evidence.
- **RETENTION ("ledger audit"):** 2–8 evidence — 06:00 alarm, balance moved,
  then 02:00 / 03:30 / 05:00 one line each; 8–14 audit failure — the one
  thing that went wrong, a missed fill; 14–24 the math — balance now =
  start + 3 wins − 1 miss; 24–30 loop — tomorrow's question as a pending
  notification, "06:00: did it hold?"
- **TOOL CHAIN:** GPT script, Kokoro TTS voice, whisper.cpp captions → SRT,
  ffmpeg cut. Exact settings: 9:16, 30fps, 1080x1920.
- **SERIES CARRY:** each Short ends with tomorrow's question, which becomes
  the next Short's hook; the running ledger persists as a pinned on-screen
  footer.

## Why this angle (distinct from peers)

Verified in #draft-laporan 09:24–09:40 WIB: Mola (280/280) and Shinobu
(277, gate 4 YA complete) both use hook alarm+saldo, caption word-pop +
highlight $, tools ElevenLabs + CapCut; Roy flagged Shinobu too similar to
Mola. Luis is different on every lock:

| Lock | Mola / Shinobu | Luis |
| --- | --- | --- |
| Hook | alarm + saldo | black screen, 03:30 notification, whispered mystery |
| Captions | word-pop, highlight $ | line captions, JetBrains Mono, highlight timestamps only |
| Tools | ElevenLabs + CapCut | GPT + Kokoro TTS + whisper.cpp + ffmpeg |
| Retention | failure-20s / receipt loop; glitch re-hook + reveal | ledger audit: evidence → missed fill → math → pending question |
| Series | "Tomorrow: lose it?" | tomorrow's question = next hook; ledger pinned footer |

## Run

```sh
python3 main.py   # writes /output/entry.txt, prints char + byte counts
```

Stdlib only. Deterministic: two runs produce byte-identical output.
