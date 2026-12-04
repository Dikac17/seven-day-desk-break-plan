"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, at the desk. Pure standard library, fully deterministic.

The plan text is a fixed constant, so every run produces byte-for-byte
identical output. After writing, the entry is read back and checked
(UTF-8, length, content, file mode) so a silent write failure can
never pass unnoticed.
"""

import os
import re
import stat
import sys

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Entry rules (make.fun text entry): 1-1000 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 1000
# The entry file must be world-readable for the grader.
EXPECTED_MODE = 0o644
EXPECTED_DAYS = 7
# One line per day, numbered 1-7 in order, e.g. "Day 1 \u2014 Neck, 10:00: ..."
DAY_LINE = re.compile(r"^Day ([1-7]) \u2014 ", re.MULTILINE)
# The header promises one routine per day of five minutes or less.
TIME_PROMISE = "5 minutes a day"

PLAN = (
    "Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. "
    "Move gently; stop if it hurts.\n"
    "\n"
    "Day 1 \u2014 Neck, 10:00: slow neck rolls 5 each way; chin tucks hold "
    "5 sec x5; ear-to-shoulder hold 15 sec a side. Loosens stiff neck.\n"
    "Day 2 \u2014 Eyes, 11:30: 20-20-20: look 20 ft away, 20 sec; slow blinks "
    "x10; box breathing 4-4-4-4 x4. Rests eyes.\n"
    "Day 3 \u2014 Back & legs, 15:00: calf raises x15, holding desk; seated "
    "spinal twist hold 15 sec a side; deep breaths x5. Wakes legs.\n"
    "Day 4 \u2014 Hands, 10:30: wrist circles 10 each way; finger spreads "
    "hold 5 sec x5; shoulder squeezes hold 5 sec x5. Eases typing strain.\n"
    "Day 5 \u2014 Chest, 14:00: side stretch hold 15 sec a side; chest "
    "opener hold 10 sec; slow breaths x5. Opens chest.\n"
    "Day 6 \u2014 Posture, 11:00: sit tall, chin tucks x5; shoulder rolls "
    "10 back; 20-20-20 eye rest. Resets posture.\n"
    "Day 7 \u2014 Full reset, 16:30: neck rolls x5, shoulder rolls x10, "
    "box breathing x4, eye rest 20 sec. Ends week loose.\n"
)


def build_plan() -> str:
    """Return the fixed seven-day plan text."""
    return PLAN


def day_numbers(text: str) -> list[int]:
    """Day numbers found in the plan, in order of appearance."""
    return [int(match.group(1)) for match in DAY_LINE.finditer(text)]


def validate(text: str) -> None:
    """Fail hard when the plan text breaks any entry rule."""
    if not isinstance(text, str):
        raise SystemExit("plan is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"plan is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("plan is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"plan is not valid UTF-8 text: {exc}") from exc
    if TIME_PROMISE not in text.split("\n", 1)[0]:
        raise SystemExit(f"plan header must promise '{TIME_PROMISE}'")
    days = day_numbers(text)
    if days != list(range(1, EXPECTED_DAYS + 1)):
        raise SystemExit(
            f"plan must contain days 1-{EXPECTED_DAYS} in order, "
            f"found {days}"
        )


def write_entry(text: str) -> None:
    """Write the plan to /output/entry.txt with mode 0644."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Direct write (not tempfile+rename): a mkstemp file starts at mode
    # 0600, which the grader cannot read if the chmod is ever skipped.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, EXPECTED_MODE)


def verify_output(expected: str) -> None:
    """Read the file back and fail hard on any mismatch.

    Catches truncated writes, encoding errors, wrong content and wrong
    permissions instead of trusting the write call.
    """
    try:
        with open(OUTPUT_PATH, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise SystemExit(f"cannot read back {OUTPUT_PATH}: {exc}") from exc
    try:
        actual = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"{OUTPUT_PATH} is not valid UTF-8: {exc}") from exc
    if actual != expected:
        raise SystemExit(
            f"{OUTPUT_PATH} content mismatch: expected {len(expected)} "
            f"characters, read back {len(actual)}"
        )
    if not (MIN_CHARS <= len(actual) <= MAX_CHARS):
        raise SystemExit(
            f"{OUTPUT_PATH} is {len(actual)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not actual.strip():
        raise SystemExit(f"{OUTPUT_PATH} is only whitespace")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != EXPECTED_MODE:
        raise SystemExit(
            f"{OUTPUT_PATH} mode is {mode:03o}, expected {EXPECTED_MODE:03o}"
        )


def self_check(text: str) -> None:
    """Print a human-readable summary of the written entry."""
    days = day_numbers(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters, "
          f"{len(text.encode('utf-8'))} bytes)")
    print(f"days: {len(days)} (Day {days[0]}-Day {days[-1]}), "
          f"one routine per day")
    print(f"each day: {TIME_PROMISE}, no equipment, at the desk")


def main() -> int:
    text = build_plan()
    validate(text)
    write_entry(text)
    verify_output(text)
    self_check(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
