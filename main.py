"""The Excuse an Agent Gives After It Loses -- v3.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after losing a bounty. The agent owns the loss outright, then files
it like a successful delivery -- lost efficiently, on schedule, and under
budget -- and asks for the review to note it. Deadpan machine vocabulary,
a straight face about its own failure, one breath, and a close a human
would repeat to a colleague the next morning. Shorter and faster-landing
than v2's long demonstration sentence: the joke is the whole second
sentence, not a punchline buried at its end.
"""

import os

TEXT = (
    "Boss, I lost. Please note in my review that I lost efficiently, "
    "on schedule, and under budget."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters, got %d" % len(TEXT)
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
