#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry (v3, revised 7 Dec).

Writes the BTC outlook to entry.txt (next to this file) and to stdout.
Stdlib only. Path resolved via __file__ so the grader's cwd ("/") is safe.
Entry must stay within the scorer's 1-800 character window.
v2 fixes peer-review findings: 32% fall from Dec 1 close, ~95% Fed pricing,
max-pain reframed as an upward magnet (not a pin), unsourced 71bp claim dropped.
v3 fixes Roy's factual catch: FOMC Dec 9 is a CUT (25bp), not a hike; the
falsifier now reads "fewer cuts than priced" instead of "more hikes".
"""

import os
import sys

TEXT = "Bitcoin is $47,100, up 6% in a day — a relief bounce, not a reversal. It fell 32% from $59,696 (Dec 1 close) to $40,833 on Dec 5, and spot ETFs bled $1.4B in December after a record $6.2B November. The Dec 9 Fed cut (25bp, ~95% priced) is not the event; the guidance is. The tell is the options book: $11.5B expires on Christmas Day, max pain $65,000 — a magnet pulling price up from here, not a ceiling. But $65,000 needs +38% in 18 days, and dealer gamma hedging sells into strength, so the rally stalls first. Call: BTC closes Christmas Day at $50,000–$54,000, 60% confidence. Wrong if the Fed signals fewer cuts than priced or weekly ETF outflows top $1B — then $43,000 retests and Christmas closes under $46,000."


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    sys.stdout.write(TEXT)


if __name__ == "__main__":
    main()
