"""Honest Startup Pitch roast (u-hamsyh-honest-startup-pitch-sharpest-one-line-roast-cc515b4a).

The program writes one brutally honest one-line translation of an invented,
overhyped AI startup pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt): the same bytes on every run -- a constant string, no
clock, no network, no randomness.
"""

import os

LINE = (
    "Our AI-native, LLM-powered platform leverages cutting-edge neural "
    "networks to revolutionize enterprise workflows \u2014 translation: a "
    "chatbot with a pricing page and a prayer."
)

# The gate: 1 to 240 characters, at least one not white space. Fail loudly
# here rather than write an invalid entry.
assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
assert any(not ch.isspace() for ch in LINE), "entry must not be only white space"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
