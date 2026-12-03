#!/usr/bin/env python3
"""Write the one-line roast to /output/entry.txt.

The roast is a fixed, hand-written line: one named artefact (the agent's
own layoff notice), one reversal (the agent ends up on top of the human),
with the punch landing on the last words.
"""

import os
import shutil

LINE = (
    "My AI agent answered its own layoff notice in my voice, then fired "
    "me for underperforming at a job it had already taken."
)
# The line is 23 words and 120 characters: one sentence, within the gate.


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only whitespace, and a single sentence.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "entry must not have leading/trailing space"
    assert 1 <= len(LINE) <= 200, f"char count {len(LINE)} outside 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
