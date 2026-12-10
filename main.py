"""Letter to Your Future Self: One Crypto Lesson.

Premise: a short letter from the writer to their own future self
about a single crypto lesson, meant to be opened years later.
The memory is specific and personal — panic-selling half an ETH
holding at 2 a.m. because a stranger's chart screamed "crash",
then waking to green candles. The lesson: never trade on someone
else's panic; write the plan down first, then check the price.
The revision replaces the flat, instructional middle ("Now you
write the plan down first... Keep it that way.") with a vulnerable,
confessional turn: the writer still hears the stranger's voice
every time a chart turns red, and begs the future self not to be
him at 2 a.m. again. Same lesson, felt instead of prescribed.
"""

import os

ENTRY = "Dear future me — remember the night you sold half your ETH at 2 a.m. because a stranger's chart screamed 'crash'? You woke up to green candles and a lesson that cost you real money: never trade on someone else's panic. I still hear that stranger's voice every time a chart turns red, so promise me this — write the plan down first, then check the price. Don't be me at 2 a.m. again. — Past you, still learning."

MIN_CHARS = 1
MAX_CHARS = 500


def write_entry():
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
