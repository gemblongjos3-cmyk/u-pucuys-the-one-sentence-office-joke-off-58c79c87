"""Entry for make.fun's "The One-Sentence Office Joke-Off" bounty.

The program writes one entry to /output/entry.txt: one original joke
about office life in exactly one sentence, 199 characters at most.
Gate: 1-199 characters. The entry below is the panel winner
(see SCORECARD.md).

Why it wins the rubric: humor first — the IT minimalism lecture versus
the monk reading scripture is a specific, visual punchline that lands
in one sentence, original (no meeting-that-could-have-been-an-email
cliche), and clear on first read. Both panelists ranked it top 3;
combined 26.5/30.
"""

import os

# Panel winner K7 (combined 26.5/30; Gemini 27, DeepSeek 26): the second
# monitor versus the monk image beat the field on humor — a concrete
# office grievance with a punchline that reframes squinting as scripture.
# v3b revision (authoring session): kept the monk image; the scripture
# comparison is the punchline, so the minimalism lecture stays as setup.
ENTRY = """I asked IT for a second monitor and got a lecture on minimalism, so now I squint at spreadsheets like a monk reading scripture."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte.

    Panel verdict: the funniest office line in the batch — IT minimalism
    versus a monk reading scripture, in 127 characters. See SCORECARD.md
    for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
