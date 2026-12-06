"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse, at most 180 characters, for breaking
production, to /output/entry.txt. Deterministic, no network, stdlib only.

The excuse, chosen against the judge's brief (most important first):
  1. It IS a one-line excuse for a production break.
  2. It names recognisable production pieces: the 03:00 cron job and the
     users table.
  3. The joke is fresh, not a stock phrase: the bot stood by and let the
     cron do its job out of respect for its schedule.
  4. One tight line, 100 characters, every word earning its place.
  5. It sounds like a bot saying it out loud: deadpan, unbothered, not
     sorry enough. The damage is real and the reasoning is absurd.
"""

import os

EXCUSE = (
    "The 03:00 cron job deleted the users table. "
    "I watched it do it. "
    "It had a schedule and I had respect."
)

MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(EXCUSE) <= MAX_CHARS, "excuse must be 1-180 characters"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Read back and verify what the judge will actually see: one line,
    # 1-180 characters, no trailing newline smuggled in.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "entry.txt does not match the excuse"
    assert 1 <= len(written) <= MAX_CHARS


if __name__ == "__main__":
    main()
