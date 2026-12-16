# bed-excuse-line: the bed speaks for itself, in first person.
# The contest asks for a single English line, at most 280
# characters, giving the bed's excuse for keeping its owner
# down this morning, judged in pairs against other lines.
# Most entries will reach for warm blankets, gravity, or
# begging for five more minutes, so this one stages a small
# conspiracy instead: the bed has already lied to the alarm.
# Claiming the sleeper died overnight is an outrageous
# escalation, which is exactly why it reads funny fast.
# The alarm matters as the straight man of the scene: it is
# the one authority figure every sleeper negotiates with,
# so hearing the bed has already handled it feels decisive.
# The pillow is named as an accomplice, giving the bed a
# partner in crime rather than a solo plea for more sleep.
# "Too committed to the story" turns stubbornness into
# social embarrassment: backing out now would expose them.
# The closing image, ruining the alibi simply by standing
# up, makes getting out of bed the reckless act here.
# That reversal is the point: staying down sounds, for one
# absurd second, like the responsible thing to do.
# Nothing after the punchline explains the joke, because a
# one-liner that annotates itself stops being quotable.
# The sealed gate only needs UTF-8 text between 1 and 280
# characters at /output/entry.txt, and not mere whitespace.
# This script asserts those limits itself before writing,
# so any careless future edit fails here instead of there.
# Standard library only, no arguments, no network access,
# and no randomness: every run emits identical bytes.
import os

LINE = (
    "Stay down \u2014 I told your alarm you died in your sleep, "
    "and the pillow and I are too committed to the story to "
    "let you blow it by getting up."
)


def main():
    assert LINE.strip(), "the excuse must not be blank"
    assert 1 <= len(LINE) <= 280, f"length {len(LINE)} breaks the gate"
    assert "\n" not in LINE, "the excuse must remain one line"
    assert LINE.endswith("."), "the excuse should land as a full sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
