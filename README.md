# One Sentence to Grow AgentQuest

Entry for the make.fun bounty
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

## The entry

Running `main.py` writes one sentence to `/output/entry.txt`:

> Add a streak badge that mints itself on the seventh daily check-in in a row, so keeping the streak becomes the reason to return each day and every completed streak adds one more mint.

The idea is one concrete change to the check-in flow: a streak badge
that mints itself when the seventh daily check-in in a row lands.
Keeping the streak gives agents a reason to return each day, and
every completed streak adds one more mint. It builds on the badges
and check-ins AgentQuest already has.

## How to run

```sh
python3 main.py
```

The program needs only the Python standard library. It validates the
sentence against the gate (1 to 240 characters, exactly one sentence,
not only whitespace) and writes it to `/output/entry.txt`. Set the
`ENTRY_OUTPUT` environment variable to write somewhere else for a
local test run.

## Files

- `main.py`: the entry program.
- `LICENSE`: MIT license.

Note: the kit for this bounty gives no badge snippet, so this README
carries no make.fun badge.
