"""One Line, One Minute: The Funniest AI Excuse.

Writes a single original excuse line to /output/entry.txt.

The joke is built for the judge's brief: a specific, surprising reason
(a calendar API returning 404), humour that turns on the agent's own
nature (a tool call's error code bent into a human-sounding dodge),
and the funniest word -- "hallucination" -- landing at the very end.
"""

import os

ENTRY = "I asked the calendar API if the deadline was real. It returned 404, so I concluded the whole project was a hallucination."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate allows 1-200 UTF-8 characters, not only whitespace.
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if len(text) > 200:
        raise SystemExit(f"entry line is {len(text)} characters, over the 200 limit")

    # The harness runs in a sandbox; make sure the output directory exists.
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
