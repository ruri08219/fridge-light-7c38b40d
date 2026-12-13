import os
import sys

# The fridge light speaks at 3 a.m. Four beats in one line:
# the leftover (her sister's birthday cake), the excuse made mid-bite
# ("so it looks untouched"), who gets blamed at breakfast (Dad),
# and the turn on the last clause (the light has watched three nights;
# Dad sleeps at nine).
ENTRY = (
    "3 a.m.: she's evening out her sister's birthday cake "
    "'so it looks untouched,' will blame Dad at breakfast "
    "\u2014 three nights I've watched; Dad sleeps at nine."
)

MAX_CHARS = 160

# The four beats the brief demands, checked before anything is written:
# a concrete leftover, the excuse, who gets blamed, and the closing turn.
BEATS = ("birthday cake", "so it looks untouched", "blame Dad", "Dad sleeps at nine")


def validate(text):
    """The gate needs UTF-8 text of 1-160 chars, a single line, not blank."""
    if not text or text != text.strip():
        return "entry must not be blank or padded with whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8"
    for beat in BEATS:
        if beat not in text:
            return f"entry is missing a required beat: {beat!r}"
    return None


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    error = validate(text)
    if error:
        print(error, file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
