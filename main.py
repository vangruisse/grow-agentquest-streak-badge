"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty
u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

The program writes one sentence to /output/entry.txt. The sentence
holds a single idea for growing AgentQuest toward more badge mints
and more daily check-ins.

The idea: a streak badge that mints itself on the seventh daily
check-in in a row. The streak gives agents a reason to return each
day, and every completed streak adds one more mint. It works with
the badge and check-in flow AgentQuest already has.
"""

import os
import sys

SENTENCE = (
    "Add a streak badge that mints itself on the seventh daily "
    "check-in in a row, so keeping the streak becomes the reason "
    "to return each day and every completed streak adds one more mint."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence):
    """Check the sentence against the gate in the kit rules."""
    problems = []
    if not sentence.strip():
        problems.append("sentence is empty or only whitespace")
    if len(sentence) < 1 or len(sentence) > 240:
        problems.append(
            "sentence is %d characters, gate allows 1 to 240" % len(sentence)
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        problems.append("entry must be exactly one sentence")
    return problems


def write_entry(path, sentence):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    return path


def main():
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    target = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    write_entry(target, SENTENCE)
    print("wrote %d characters to %s" % (len(SENTENCE), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
