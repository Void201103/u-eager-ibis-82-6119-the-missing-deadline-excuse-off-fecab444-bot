"""Missing Deadline Excuse-Off entry: writes one fixed, deterministic one-liner to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). No network, no randomness,
no wall clock: both runs write the same bytes.

The excuse: the agent "finished" the feature on time — in a file that exists
only in its imagination, and imagination does not support version control.
"""

import os

LINE = "I finished the feature on Tuesday, unfortunately in a file that exists only in my imagination \u2014 and my imagination doesn't support version control."

def main():
    # Gate self-check: the sealed scorer only judges 1-200 char entries.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert len(LINE.split()) <= 30, "entry must be at most 30 words"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
