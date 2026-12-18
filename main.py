"""Title: Eight Dots, Copied Exactly

Drafts considered (GPT brainstormed, I rewrote):
1. DELETE FROM customers, pressed Enter for a new line - classic, but
   every developer has heard a version of it.
2. Login rejects the eight password dots copied from a screenshot - the
   evidence is literally in the subject line. Chosen.
3. Charged 19 times for clicking Buy Now 19 times - good, but the store
   shares the blame; the brief wants the reporter obviously at fault.

Why it works: no explanation needed. The dots are the punchline and the
confession at the same time.

Revision: kept exactly eight dots - a believable password length - and
"straight from the screenshot" so the reporter convicts himself.
"""

import os
from pathlib import Path

ENTRY = (
    "BUG: login keeps rejecting \u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022 "
    "even though I copied my password straight from the screenshot"
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
