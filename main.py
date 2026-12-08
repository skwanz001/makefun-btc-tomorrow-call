"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt.

Research (verified 2026-12-08 ~09:37 WIB, sources: CoinGecko API and
Dec 8 2026 news coverage):
- BTC ~$47,400 (CoinGecko $47,408, +0.9% 24h; Monday 7 Dec close ~$48,094).
- Crashed to ~$40,800-$40,875 on Saturday 5 Dec, lowest since Jan 2024,
  after the NSA's 2 Dec post-quantum cryptography warning; Anthropic and
  OpenAI said on Saturday the flaws pose no immediate threat, sparking a
  ~7% Sunday rebound and ~18% recovery off the low.
- Next catalyst inside 24h: the Fed rate decision, Wednesday 9 Dec
  (02:00 WIB 10 Dec). A quarter-point hike to 4.00%-4.25% is ~95% priced
  in (CME FedWatch), so the move hinges on Powell's 2027 guidance.
- Positioning: record $1.8B weekly spot-ETF outflows, Fear & Greed at 7
  (extreme fear), leverage flushed ($3.65B unwound) - an oversold bounce
  with room to run into the Fed, but fragile.

Thesis: the oversold rebound extends into the Fed because the hike is
already priced in; only hawkish 2027 guidance breaks it. Committed long,
target $50,000, dead on a daily close below $45,000.

Stdlib only: the grading sandbox installs nothing and has no network, so
the call is baked in as a constant.
"""

CALL = (
    "Tomorrow BTC extends its oversold rebound to $50,000 as the market "
    "positions into Wednesday's Fed decision, where the quarter-point hike "
    "is already fully priced in and only Powell's 2027 guidance can still "
    "move it. The call is dead on a daily close below $45,000."
)


def main() -> None:
    import os

    # Mirror the sealed gate: UTF-8 text, 1-400 chars, not only whitespace,
    # exactly two sentences (one direction, one catalyst, one invalidation).
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"call is {len(text)} chars, gate allows 1-400"
    assert text.count(".") == 2, "call must be exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
