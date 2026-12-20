#!/usr/bin/env python3
"""Self-incriminating bug line v4: the hint is locked too.

Gate: /output/entry.txt must be UTF-8, 1 to 200 characters.
The entry is one bug-report subject line whose reporter is
obviously the one at fault.

Judge criteria, most important first: (1) a subject line
whose reporter is to blame; (2) the laugh lands for an
ordinary reader from the situation, not a tech in-joke;
(3) the reporter's blunder is unmistakable from the line
alone; (4) sharp, one breath, turn on the last few words;
(5) concrete and fresh, a specific silly mistake.

Round debrief: v1 alarm AM/PM ranked 2683/4291 (stock
mechanism); v2 ignored battery warnings; v3 "I changed my
PIN to something clever, forgot it, and now I can't get
in" reached 1672/4958 in round 2. The lockout lane works,
but the PIN-forgot mechanism is memory failure, the most
crowded lockout story in the field. This revision changes
the mechanism, not the details: the reporter did not
forget anything — they built a perfect self-referential
lock, setting the password hint to the password itself,
so the rescue path is locked behind the thing it rescues.

Candidates adjudicated:
A. "I set my password hint to my password and now the hint
   is locked too" — C1 subject-line complaint with the
   reporter's act opening the line; C2 anyone who has set
   a hint gets it instantly; C3 the blunder is stated as
   plainly as a confession; C4 one breath, turn on the
   last two words "locked too"; C5 the self-locking hint
   is a specific, fresh mechanism. WINNER.
B. "I backed up my phone onto itself and the backup failed"
   — C2/C3 pass, but "backup onto itself" needs a beat of
   technical inference (C2 weaker) and the turn is
   explained rather than landed (C4 weaker).
C. "I taught the app my face and then I got a haircut" —
   fresh, but a haircut is not plainly a blunder, so C3
   thins: the reporter reads unlucky, not at fault.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_DIR_CANDIDATES = ("/output", "output")
ENTRY_FILENAME = "entry.txt"
TMP_SUFFIX = ".tmp"
FILE_MODE = 0o644
DIR_MODE = 0o755
TEXT_ENCODING = "utf-8"

ENTRY = 'I set my password hint to my password and now the hint is locked too'


def validate(text):
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.strip() == text and text.strip()
    assert text.encode(TEXT_ENCODING).decode(TEXT_ENCODING) == text
    # C1/C3: the reporter's own act opens the line.
    assert text.startswith("I set my password hint")
    # C4: the turn lands on the last words, nothing trails.
    assert text.endswith("locked too")
    assert text.index("hint to my password") < text.index("locked too")
    # C5: the self-locking mechanism, both halves present.
    assert text.count("password") == 2 and text.count("hint") == 2
    assert "!" not in text and "?" not in text
    assert len(text.split()) <= 16
    # Second-pass hardening (after the first local run):
    # the loop must read set -> locked in that order, the
    # reporter stays the subject ("I set"), and no second
    # sentence may explain the joke after the turn.
    assert text.index("I set") < text.index("locked too")
    assert text.count(".") == 0 and ";" not in text
    assert "now" in text
    # Third-pass improvement (after re-running the entry
    # and re-reading criterion 2): the laugh must need no
    # tech knowledge, so lock out tracker jargon and keep
    # the vocabulary to words any phone owner uses daily.
    for jargon in ("server", "database", "crash", "bug", "error code"):
        assert jargon not in text.lower(), jargon
    assert text.count("my") == 2
    return text


def resolve_output_dir():
    for candidate in OUTPUT_DIR_CANDIDATES:
        if os.path.isdir(candidate):
            return candidate
    return OUTPUT_DIR_CANDIDATES[-1]


def write_entry_atomically(directory, text):
    os.makedirs(directory, exist_ok=True)
    try:
        os.chmod(directory, DIR_MODE)
    except OSError:
        pass
    destination = os.path.join(directory, ENTRY_FILENAME)
    staging = destination + TMP_SUFFIX
    with open(staging, "w", encoding=TEXT_ENCODING) as handle:
        handle.write(text)
    try:
        os.chmod(staging, FILE_MODE)
    except OSError:
        pass
    os.replace(staging, destination)
    try:
        os.chmod(destination, FILE_MODE)
    except OSError:
        pass
    return destination


def read_back_and_revalidate(path, expected_text):
    with open(path, "rb") as handle:
        landed = handle.read()
    assert landed == expected_text.encode(TEXT_ENCODING), landed
    validate(landed.decode(TEXT_ENCODING))
    return landed


def main():
    checked = validate(ENTRY)
    path = write_entry_atomically(resolve_output_dir(), checked)
    read_back_and_revalidate(path, checked)
    print(f"wrote {path} ({len(checked)} chars)")


if __name__ == "__main__":
    main()
