"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, at the desk. Pure standard library, fully deterministic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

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


def main() -> None:
    text = PLAN
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"plan is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise SystemExit("plan is only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
