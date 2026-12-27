"""Balanced brackets checker (make.fun: first to pass).

Reads the single input file from the input directory and writes one
verdict per line -- the lowercase word ``true`` or ``false`` -- to the
output file with the same stem.

How it works
------------
The whole file is handled as raw bytes, never decoded as text:

* Only the six ASCII bracket bytes ``( ) [ ] { }`` and the line-feed
  byte matter.  In UTF-8 every byte of a multi-byte character is at
  least 0x80, so no byte of an emoji, a wide/fullwidth bracket, a
  byte-order mark or any other script can ever be mistaken for one of
  the six brackets.  NUL bytes and other control characters are just
  bytes that get deleted.
* ``bytes.translate`` deletes every byte except the six brackets and
  LF, at C speed.  What remains is, per line, exactly the bracket
  sequence the brief asks about -- brackets inside quotes, after a
  backslash or in a comment still count, because nothing about the
  surrounding text survives to give them a special meaning.
* Lines end at LF and nowhere else: the filtered bytes are split on
  ``b"\\n"`` only, so vertical tab, form feed, U+0085, U+2028 and
  U+2029 stay inside their line (they are deleted as non-brackets,
  but they never split a line).  The file ends with one trailing LF,
  so splitting leaves one extra empty piece after the last line;
  exactly that piece is dropped, which keeps genuinely empty lines
  -- first, last, or anywhere -- intact.
* Each line is checked with an explicit stack (a ``bytearray`` of the
  closing brackets still owed), never recursion, so a nest 10,800
  brackets deep is no trouble.  A closer that does not match the top
  of the stack, a closer with an empty stack, or openers left over
  at the end of the line each make the line unbalanced.  A line with
  no brackets at all -- including an empty line -- is balanced, and
  a line with an odd number of brackets can never pair up, so it is
  unbalanced without a scan.  Short lines repeat a lot in a file of
  hundreds of thousands of them, so verdicts for lines of at most 64
  brackets are cached; long lines are always scanned directly, so
  hashing them never costs more than the scan itself.

The answer is written as bytes, one ``true``/``false`` plus LF per
input line, in input order, with nothing else in the file.
"""

import os

# Bytes that survive filtering: LF plus the six bracket characters.
_KEEP = b"\n()[]{}"
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# For each opening bracket byte, the closing byte it is owed; every
# other byte maps to 0, which no bracket byte equals.
_CLOSER_TABLE = [0] * 256
for _opener, _closer in ((ord("("), ord(")")), (ord("["), ord("]")),
                         (ord("{"), ord("}"))):
    _CLOSER_TABLE[_opener] = _closer


def is_balanced(brackets):
    """Return True when a line's bracket bytes nest correctly."""
    if len(brackets) & 1:
        return False  # brackets pair up, so an odd count never balances
    owed = bytearray()  # closing brackets still expected, innermost last
    table = _CLOSER_TABLE
    for byte in brackets:
        closer = table[byte]
        if closer:
            owed.append(closer)
        elif owed and owed[-1] == byte:
            owed.pop()
        else:
            # A closer with nothing open, or kinds that cross.
            return False
    return not owed


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = sorted(os.listdir(input_dir))
    input_name = next((n for n in names if n.endswith(".in")), names[0])
    with open(os.path.join(input_dir, input_name), "rb") as handle:
        data = handle.read()

    if data:
        lines = data.translate(None, _DELETE).split(b"\n")
        if data.endswith(b"\n"):
            # The trailing LF ends the last line; it does not start
            # another one.  Drop only the piece after it.
            lines.pop()
    else:
        lines = []

    verdicts = []
    cache = {}  # verdicts of short lines, which tend to repeat
    for line in lines:
        if len(line) <= 64:
            verdict = cache.get(line)
            if verdict is None:
                verdict = b"true\n" if is_balanced(line) else b"false\n"
                cache[line] = verdict
        else:
            verdict = b"true\n" if is_balanced(line) else b"false\n"
        verdicts.append(verdict)

    os.makedirs(output_dir, exist_ok=True)
    output_name = os.path.splitext(input_name)[0] + ".out"
    with open(os.path.join(output_dir, output_name), "wb") as handle:
        handle.write(b"".join(verdicts))


if __name__ == "__main__":
    main()
