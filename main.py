#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-call, two-sentence BTC price call for tomorrow
(9 December 2026) to /output/entry.txt.

The call was researched at build time from live market data
(8 Dec 2026 ~07:05 WIB): BTC ~$47,420, up ~2.2% in 24h, rebounding
from Saturday's ~$40,875 capitulation low after the NSA post-quantum
warning triggered >$4.5B of liquidations, then Anthropic and OpenAI's
joint statement that their encryption findings pose no immediate
threat. The program itself is deterministic and needs no network:
it writes the researched call verbatim so it runs identically in
the grading sandbox.

Invalidation: a daily close below $45,000 voids the call because it
breaks the bounce structure the call rests on — the recovery from
Saturday's capitulation low would have failed, and the short-covering
thesis no longer holds. The $45,000 line sits above the $40,875 low
but below the current ~$47,420 level, so it separates a normal
pullback from a failed bounce. The 400-byte gate in main() keeps the
entry inside the bounty's size limit.
"""

import os
import sys

CALL = (
    "Tomorrow BTC pushes higher to $50,000 as the oversold bounce off "
    "Saturday's $40,875 capitulation low keeps running on short-covering "
    "after Anthropic and OpenAI confirmed their encryption findings pose "
    "no immediate threat. "
    "The call is dead on a daily close below $45,000."
)


def main() -> int:
    text = CALL.strip()
    if not (1 <= len(text.encode("utf-8")) <= 400):
        print(f"entry length out of gate: {len(text.encode('utf-8'))} bytes",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
