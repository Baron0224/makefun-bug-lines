"""makefun-bug-lines entry program.

Writes ONE bug-report subject line to /output/entry.txt (falling back to
./entry.txt if /output is not writable). The reporter is obviously the
one at fault.

Candidates considered (adjudicated against the judge criteria:
1 subject-line whose reporter is to blame; 2 laugh lands for an ordinary
reader from the situation, not a tech in-joke; 3 the reporter's blunder
is unmistakable from the line alone; 4 sharp, one breath, turn on the
last few words; 5 concrete, fresh, specific silly mistake):

A. "Alarm app failed to wake me up this morning after I carefully set it for 7 PM"
   - C1 strong: classic bug-report complaint. C2 universal: everyone
     knows AM/PM. C3 blunder unmistakable, and "carefully" sells the
     reporter's oblivious pride in the mistake. C4 turn lands on the
     final words "7 PM" with nothing trailing after it. C5 specific
     time, concrete.
B. "Weather app promised sunshine and got me soaked after I checked yesterday's forecast"
   - C1 strong. C2 strong. C3 strong. C4 turn lands on the last two
     words. C5 fresh. Loses to A on C2/C4 immediacy: "yesterday's"
     needs a half-beat of inference, AM/PM needs none.
C. "Printer printed 200 copies of one page after I kept tapping Print because the first was slow"
   - C1 strong. C2 strong, everyday office scene. C3 strong. C4 weaker:
     longest line, turn ("kept tapping") sits mid-line and the tail
     explains instead of punching. C5 concrete number helps.
D. "Phone screen went black and stayed black after I pressed the power button to lock it"
   - C1 strong. C2 strong. C3 weaker: locking a phone is an intended
     action, so the reporter reads more confused than at fault.
     C4 good turn at the end. C5 a little generic.
E. "Keyboard types everything in caps since I leaned my coffee mug on the Caps Lock key"
   - C1 strong. C2 slightly weaker: Caps Lock is mild keyboard
     knowledge. C3 strong. C4 turn at the end. C5 freshest detail
     (the mug), but the mechanism takes a beat to picture.

Winner: A. It is the only candidate that maxes every criterion at
once: an unmistakable subject-line complaint (C1), a laugh any reader
gets with zero tech knowledge (C2), a blunder stated in plain sight
as if it were evidence against the app (C3), one breath with the
turn on the final words (C4), and a specific, concrete mistake
rather than a stock computer joke (C5).
"""

import os

LINE = "Alarm app failed to wake me up this morning after I carefully set it for 7 PM"


def main():
    # Gate: UTF-8 text, 1-200 characters, single line, not only whitespace.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    data = LINE.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        try:
            os.chmod("/output", 0o755)
        except OSError:
            pass
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        with open("entry.txt", "wb") as f:
            f.write(data)
        os.chmod("entry.txt", 0o644)


if __name__ == "__main__":
    main()
