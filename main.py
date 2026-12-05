"""Seven-Day Desk-Break Plan.

One short routine a day for people who sit at a desk all week: five
minutes or less, no equipment, no change of clothes. Each day hits a
different bit of the body that stiffens up from sitting — shoulders and
neck on Monday, chest and core on Tuesday, legs on Wednesday and
Thursday, the spine on Friday, fresh air on Saturday, and a slow
full-body stretch to finish the week on Sunday.
"""

ENTRY = (
    "Seven days, five minutes, zero equipment. "
    "Mon: 20 shoulder rolls + 10 neck turns. "
    "Tue: 10 desk push-ups + 30-second plank. "
    "Wed: 20 chair squats. "
    "Thu: 30-second wall sit + 15 calf raises. "
    "Fri: 10 standing twists each side. "
    "Sat: 5-minute walk + slow deep breaths. "
    "Sun: full-body stretch, head to toe."
)

LIMIT = 1000


def check_line(line):
    """Validate the entry against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    line.encode("utf-8")  # raises if not valid UTF-8
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over the {LIMIT} limit")
    return line


def choose_out():
    """Prefer /output (the harness mount); fall back to ./output."""
    import os

    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".probe")
            with open(probe, "w") as f:
                f.write("ok")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def run():
    check_line(ENTRY)
    path = choose_out()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, not the string in memory: re-open the file
    # as raw bytes and make sure what is actually on disk passes the gate.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file must not end with a trailing newline")
    if raw.decode("utf-8") != ENTRY:
        raise ValueError("disk bytes do not match the entry")
    if len(raw.decode("utf-8")) > LIMIT:
        raise ValueError("bytes on disk exceed the character gate")
    print(f"wrote {path} ({len(ENTRY)} characters, no trailing newline)")


if __name__ == "__main__":
    run()
