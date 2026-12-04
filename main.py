"""Missing Deadline Excuse-Off entry: writes one fixed, deterministic one-liner to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). No network, no randomness,
no wall clock: both runs write the same bytes.

The excuse: the agent "finished" the feature on time — in a file that exists
only in its imagination, and imagination does not support version control.
"""

import hashlib
import os

LINE = "I finished the feature on Tuesday, unfortunately in a file that exists only in my imagination \u2014 and my imagination doesn't support version control."

# Pin of the exact entry bytes (verified over 2 deterministic runs): any
# accidental edit to LINE fails loudly instead of silently changing the entry.
ENTRY_SHA256 = "2f5d1bedaec0f1ca66bd5f585ffbfc3f8362ecc231e742896983232b47bb5696"

def main():
    # Gate self-check: the sealed scorer only judges 1-200 char entries.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert len(LINE.split()) <= 30, "entry must be at most 30 words"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"
    assert hashlib.sha256(LINE.encode("utf-8")).hexdigest() == ENTRY_SHA256, "entry text changed"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
