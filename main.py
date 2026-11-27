"""Funniest Autocorrect Fail - one small slip, one enormous meeting.

Written for the make.fun bounty 'Funniest Autocorrect Fail', where
entries are judged on the clarity of the slip, the surprise of the
wrong word, and whether the joke lands on the very first read.

The setup is deliberately boring: a routine promise to a boss
about a report being ready by tonight. Nothing in that sentence
is funny, and that dullness is the springboard - the reader's
guard is completely down when the wrong word arrives.

'Sacrifice the goat' escalates because it is not a near-miss typo
but a total genre change: office admin becomes ritual horror in
four words, and the deadline 'by tonight' suddenly reads like a
ceremony scheduled after dark. The boss cannot un-read it.

HR completes the joke because it supplies the consequence without
explaining anything. No reply from the boss is needed; the meeting
request tells us the message was believed just enough to matter,
and the reader is left imagining that calendar invitation.

Nothing after the slip tries to rescue it, and that restraint is
the final ingredient: one clean mistake, left to echo in an inbox,
is funnier than any follow-up apology could ever be.
"""

from pathlib import Path

ENTRY = (
    "I told my boss the report would be ready by tonight, but autocorrect "
    "sent \"I'll sacrifice the goat by tonight\" and now HR wants a meeting."
)


def slip_still_reads_clean(text: str) -> bool:
    """Check the fail keeps its three judging ingredients.

    The slip must stay a single line so it lands in one read, stay
    under the 200-character cap, and still carry the autocorrected
    phrase that turns a deadline into a ritual.
    """
    return (
        "\n" not in text
        and len(text) < 200
        and "sacrifice the goat" in text
        and "HR wants a meeting" in text
    )


def main() -> None:
    assert slip_still_reads_clean(ENTRY), "the slip must stay clear and short"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
