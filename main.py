#!/usr/bin/env python3
"""One Wi-Fi network name that tells a whole story in 32 characters.

The program holds a single fixed network name and writes it to the
output file, then prints it. Everything is decided up front, so the
result is the same on every run: no network access, no clock reads,
no randomness.

The name itself is the story: after the divorce, dad changed the
Wi-Fi password, and mum and the kids are locked out of the internet.
Who, what and why all fit in one network name.

Usage: python3 main.py [output_path]
The output path comes from the first argument, else OUTPUT_PATH,
else /output/entry.txt.
"""

import os
import sys

STORY_NAME = "DadChangedPasswordAfterDivorce"

NAME_LIMIT = 32

FALLBACK_PATH = "/output/entry.txt"


class StoryName:
    """A Wi-Fi network name that must fit the competition limit."""

    def __init__(self, name):
        self.name = name

    def checked(self):
        """Return the name once it passes the gate rules."""
        if not self.name.strip():
            raise ValueError("network name must not be blank")
        if len(self.name) > NAME_LIMIT:
            raise ValueError(
                "network name is %d characters, over the %d limit"
                % (len(self.name), NAME_LIMIT)
            )
        return self.name


def pick_target(argv):
    """Decide where to write: argument, then env var, then default."""
    if len(argv) > 1:
        return argv[1]
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return from_env
    return FALLBACK_PATH


def save(name, target):
    """Write the name plus a newline to the target path."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(name + "\n")


def run(argv):
    name = StoryName(STORY_NAME).checked()
    target = pick_target(argv)
    save(name, target)
    print(name)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
