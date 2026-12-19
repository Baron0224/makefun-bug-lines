"""Self-Incriminating Bug Lines — round-3 revision entry program.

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

Round debriefs:
  * v1 ("Alarm app failed to wake me up this morning after I carefully
    set it for 7 PM") ranked 2683/4291, score 471072. The AM/PM
    mix-up is the most stock mechanism in the field (C5 fail), and
    the blunder sat at the end of a generic complaint (no hook).
  * v2 ("I ignored twelve low-battery warnings and now my phone
    won't turn on") ranked 1672/4958 in round 2, score 473707.
    Hook-first structure and the counted detail lifted the rank,
    but the score barely moved: the "ignored the system, then
    surprise" engine is spent. The r2 board around 1672 shows why
    a delete-family line would not fix it either: rank 1668 is a
    "deleted my 212 photos after I clicked Delete all" line, 1677
    is "Delete All, Apparently", and the r2 samples carry "Delete
    These Photos" and a wedding-photos loss. Deletion is the
    crowded lane at exactly our band. The r2 samples that win
    share a different DNA: quantified persistence against the
    machine ("Pressed nine times to confirm", "Pressed Save 47
    times to confirm the bug") and a reporter locked out by their
    own cleverness. v3 takes the lockout lane, which no neighbour
    occupies (1676 "Smart lock code confession" is a door lock,
    not a self-lockout), and states the forgetting outright so
    C3 needs no inference.

Three candidates adjudicated against C1-C5:

A. "I changed my PIN to something clever, forgot it, and now I can't get in"
   - C1: a lockout complaint filed as a bug report; the reporter
     states both causes (changed it, forgot it) in the same breath
     as the complaint, so the subject-line shape holds.
   - C2: PINs need zero tech knowledge; everyone has been locked
     out by a password they were proud of five minutes earlier.
   - C3: strongest of the three. "something clever" is the
     reporter's own pride quoted back at them, and "forgot it"
     removes the inference the earlier PIN draft relied on: the
     blunder is stated, not implied.
   - C4: one breath; the turn ("can't get in") is the last three
     words and nothing trails after it.
   - C5: the specific, self-flattering detail is "something
     clever" - the mistake is vanity, not a stock delete or
     alarm joke, and the lockout lane is empty at our band.
   WINNER.

B. "I emptied the trash to free up space and now my only copy is gone"
   - C1/C2/C3 all pass and it is the shortest candidate, which
     helps the byte tie-break. But the r2 board kills it: delete
     lines already sit at 1668 and 1677 with delete samples above
     them, so this enters the most crowded mechanism in the field
     at our exact band (C5 fail by evidence, not by taste).
     Rejected on the r2 board.

C. "I denied the maps app my location and now it can't tell where I am"
   - C1/C3 are hard: denying a permission then complaining the
     feature is off is textbook self-incrimination. But its
     engine - refuse the system, then act surprised - is the same
     engine v2 just ran to a flat score, so it risks repeating
     v2's result in new clothes (C5 weak). Loses to A on freshness.

Winner: A. It is the only candidate that maxes every criterion at
once on the r2 evidence: a lockout bug report (C1), a laugh any
reader gets (C2), a blunder stated outright with the reporter's
pride attached (C3), one breath with the turn on the final words
(C4), and a mechanism the r2 board leaves empty (C5).
"""

import os
import re

LINE = "I changed my PIN to something clever, forgot it, and now I can't get in"

# --- Sealed gate + optimal interval -------------------------------------
# Sealed gate: 1..200 chars. Optimal interval: one breath with the turn
# on the last few words; the ranking tie-break favours fewer bytes, so
# the line must stay tight. 45..95 chars holds a full cause->consequence
# arc without padding.
GATE_MIN, GATE_MAX = 1, 200
OPT_MIN, OPT_MAX = 45, 95

# First-clause hook: the line must open with the reporter's own act.
SELF_CAUSED_VERBS = {
    "changed", "ignored", "muted", "slid", "deleted", "turned",
    "blocked", "switched", "pressed", "tapped", "set", "left",
    "plugged", "denied", "emptied",
}
# Consequence clause must carry the complaint (the "bug").
COMPLAINT_MARKERS = ("can't", "won't", "never", "nothing", "dead",
                     "black", "silent", "gone")
# Throat-clearing / filler that delays the turn or explains the joke.
FILLER_WORDS = {
    "carefully", "just", "really", "very", "actually", "basically",
    "please", "help", "urgent", "somehow", "literally", "simply",
}
FILLER_OPENERS = ("so ", "well ", "hi ", "bug:", "issue:", "help:")
# The concrete specific detail must ride in the hook clause: either a
# count, or the self-flattering lock detail ("something clever" + PIN).
NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "dozen",
}
LOCK_DETAIL_WORDS = {"pin", "clever"}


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
    assert len(first) <= 60, "first clause must land the hook fast"
    # Consequence clause carries the complaint, punch on the last words.
    assert any(m in rest for m in COMPLAINT_MARKERS), "consequence must state the 'bug'"
    punch_window = " ".join(rest.split()[-3:])
    assert any(m in punch_window for m in COMPLAINT_MARKERS), \
        "complaint marker must land in the closing punch window"
    assert rest.split()[-1] in {"in", "on", "nothing", "dead", "black",
                                 "silent", "gone", "me"}, \
        "punch word must close the line"
    # Required elements: first-person reporter + one concrete detail
    # in the hook clause (C3: the blunder lands before the joint).
    assert re.search(r"\bI\b", line), "first-person reporter required"
    words = {w.strip(",").lower() for w in line.split()}
    first_words = {w.strip(",").lower() for w in first.split()}
    assert first_words & NUMBER_WORDS or re.search(r"\d", first) \
        or LOCK_DETAIL_WORDS <= first_words, \
        "a concrete specific detail is required in the hook clause"
    # No filler, no throat-clearing openers.
    assert not (words & FILLER_WORDS), "filler words delay the turn"
    assert not line.lower().startswith(FILLER_OPENERS), "no throat-clearing opener"
    # Blunder-order lock (C3): pride first, forgetting second,
    # lockout last - reordering any beat breaks the confession.
    assert line.index("something clever") < line.index("forgot it")
    assert line.index("forgot it") < line.index("can't get in")
    # Lane lock (r2 evidence): the delete family already crowds
    # ranks 1668-1677, so no deletion verb may re-enter the line.
    assert not (words & {"deleted", "emptied", "trash", "photos"}), \
        "delete-family mechanism is crowded at our band (r2 board)"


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
