"""Self-Incriminating Bug Lines — round-2 revision entry program.

Writes ONE bug-report subject line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, else /output). The reporter is obviously the
one at fault and never notices.

Sealed gate (from the competition rules): /output/entry.txt must be
UTF-8 text of 1 to 200 characters, not only white space. Only a valid
entry goes before the judge. Ties on win rate go to the smaller text,
so length is spent only where it buys laugh.

Judge brief, most important first:
  C1  The line is the subject line of a software bug report whose
      reporter is obviously the one to blame (on-subject or it loses).
  C2  The laugh lands for an ordinary reader who has never opened a
      bug tracker; it comes from the situation, not a tech in-joke.
  C3  The reporter's own blunder is unmistakable from the line alone,
      as though the person typing it caused the bug and never noticed.
  C4  Sharp and quick: reads in one breath, no setup, no explaining,
      and the turn arrives on the last few words.
  C5  Details are concrete and fresh: a specific silly mistake, not a
      stock joke about computers.

Round-1 debrief: v1 ("Alarm app failed to wake me up this morning after
I carefully set it for 7 PM") ranked 2683/4291. The AM/PM alarm mix-up
is the most stock mechanism in the field (C5 fail), the first nine
words are a generic complaint with the blunder buried at the end (no
hook), and padding ("up this morning after") delays the turn. This
revision inverts the structure: the reporter's own act opens the line
(hook in the first clause), one conjunction carries cause to
consequence, and the complaint lands as the final words.

Three candidates adjudicated against C1-C5:

A. "I ignored twelve low-battery warnings and now my phone won't turn on"
   - C1: reads as a bug-report subject; the reporter files a dead-phone
     complaint whose cause is stated in the same breath.
   - C2: low-battery warnings need zero tech knowledge; anyone who has
     owned a phone has ignored one.
   - C3: strongest of the three. "ignored twelve" quantifies the
     obliviousness — the reporter dismissed the warning a dozen times
     and still types the line as if the phone betrayed them.
   - C4: one breath, no setup. The turn ("won't turn on") is the last
     three words; nothing trails after the punch.
   - C5: the specific count "twelve" is the fresh detail; the
     mechanism (warnings ignored, then surprise) is not the stock
     alarm/AM-PM or delete-all-photos joke crowding the field.
   WINNER.

B. "I muted the group chat for a year and now it tells me nothing"
   - C1/C2 pass: subject-line shape, universal situation.
   - C3 weaker: muting a chat for a year is a deliberate, defensible
     choice, so the reporter reads as mildly surprised rather than
     plainly at fault; the consequence is the feature working exactly
     as set, which thins the laugh.
   - C4 good ("nothing" last), C5 decent ("for a year"), but the
     mute/silent mechanism is crowded and the blunder lacks A's
     quantified obliviousness. Loses on C3, then C5.

C. "I slid brightness to zero to save battery and now the screen is pitch black"
   - C1/C4 pass: subject-line shape, "pitch black" lands last.
   - C2 weaker: the reader must picture a brightness slider and know
     zero means invisible — a half-beat of device knowledge A never
     asks for.
   - C3 weaker: "to save battery" gives the reporter a sensible
     motive, so they read as unlucky rather than oblivious.
   - C5: concrete, but the battery theme without a specific count is
     less fresh than A's twelve ignored warnings. Loses on C2/C3.

Winner: A. It is the only candidate that maxes every criterion at
once: hook-first self-incrimination (C1/C3), a laugh with no tech
knowledge (C2), one breath with the turn on the final words (C4),
and a specific, counted blunder instead of a stock joke (C5).
"""

import os
import re

LINE = "I ignored twelve low-battery warnings and now my phone won't turn on"

# --- Sealed gate + optimal interval -------------------------------------
# Sealed gate: 1..200 chars. Optimal interval: one breath with the turn
# on the last few words; the ranking tie-break favours fewer bytes, so
# the line must stay tight. 45..95 chars holds a full cause->consequence
# arc without padding.
GATE_MIN, GATE_MAX = 1, 200
OPT_MIN, OPT_MAX = 45, 95

# First-clause hook: the line must open with the reporter's own act.
SELF_CAUSED_VERBS = {
    "ignored", "muted", "slid", "deleted", "turned", "blocked",
    "switched", "pressed", "tapped", "set", "left", "plugged",
}
# Consequence clause must carry the complaint (the "bug").
COMPLAINT_MARKERS = ("won't", "never", "nothing", "dead", "black", "silent", "gone")
# Throat-clearing / filler that delays the turn or explains the joke.
FILLER_WORDS = {
    "carefully", "just", "really", "very", "actually", "basically",
    "please", "help", "urgent", "somehow", "literally", "simply",
}
FILLER_OPENERS = ("so ", "well ", "hi ", "bug:", "issue:", "help:")
NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "dozen",
}


def validate(line: str) -> None:
    """Raise AssertionError if the line breaks any entry rule."""
    # Gate: UTF-8, 1-200 chars, not only whitespace, single line.
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert GATE_MIN <= len(line) <= GATE_MAX, "sealed gate: 1-200 characters"
    line.encode("utf-8")  # must be encodable as UTF-8
    # Optimal interval: one breath, no padding.
    assert OPT_MIN <= len(line) <= OPT_MAX, "outside optimal one-breath interval"
    # One clean punchline: no second sentence, nothing trailing the turn.
    assert not re.search(r"[.!?]", line), "no sentence punctuation; punch ends the line"
    assert line == line.strip(), "no leading/trailing whitespace"
    # One-breath rhythm (C4): single spaces only. A double space reads
    # as a typing artifact and breaks the subject-line cadence.
    assert "  " not in line, "single spaces only; no typing artifacts"
    # Exactly one cause->consequence joint.
    assert line.count(" and ") == 1, "exactly one ' and ' joint"
    first, _, rest = line.partition(" and ")
    # Hook in the first clause: opens with the reporter's own act.
    assert first.startswith("I "), "hook first: line opens with the reporter"
    verb = first.split()[1].lower()
    assert verb in SELF_CAUSED_VERBS, "first clause must state a self-caused act"
    assert len(first) <= 45, "first clause must land the hook fast"
    # Consequence clause carries the complaint, punch on the last words.
    # The marker must sit inside the closing three-word punch window
    # (C4: the turn arrives on the last few words), not merely
    # somewhere in the consequence clause.
    assert any(m in rest for m in COMPLAINT_MARKERS), "consequence must state the 'bug'"
    punch_window = " ".join(rest.split()[-3:])
    assert any(m in punch_window for m in COMPLAINT_MARKERS), \
        "complaint marker must land in the closing punch window"
    assert rest.split()[-1] in {"on", "nothing", "dead", "black", "silent", "gone", "me"}, \
        "punch word must close the line"
    # Required elements: first-person reporter + one concrete detail.
    # The counted detail must ride with the hook in the first clause
    # (C3: quantified obliviousness lands before the joint, while the
    # reader is still meeting the reporter).
    assert re.search(r"\bI\b", line), "first-person reporter required"
    words = {w.strip(",").lower() for w in line.split()}
    first_words = {w.strip(",").lower() for w in first.split()}
    assert first_words & NUMBER_WORDS or re.search(r"\d", first), \
        "a concrete specific detail (count) is required in the hook clause"
    # No filler, no throat-clearing openers.
    assert not (words & FILLER_WORDS), "filler words delay the turn"
    assert not line.lower().startswith(FILLER_OPENERS), "no throat-clearing opener"


def main() -> None:
    validate(LINE)
    data = LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
