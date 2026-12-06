"""Entry for the make.fun bounty "What You'd Do With Your Last $100".

Writes a single line of at most 280 characters to /output/entry.txt,
saying exactly what the entrant would spend their last $100 on and why.
Pure standard library, deterministic: the same bytes on every run.
"""

ENTRY = (
    "I'd spend my last $100 on a week's groceries, a second-hand kettle, "
    "and the bus fare to the job interview I've been putting off \u2014 "
    "because the week I'm already in is the one that needs saving, "
    "not some future version of me."
)


def main():
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if len(text) > 280:
        raise ValueError(
            "entry must be at most 280 characters, got %d" % len(text)
        )
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    encoded = text.encode("utf-8")
    if len(encoded) != len(text.encode("utf-8")):
        raise ValueError("entry must be valid UTF-8")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
