# Balanced Brackets Checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/IqbalRebel21/musecloe-brackets-20261227/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/IqbalRebel21/musecloe-brackets-20261227/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of the input file, writes `true` when the line's
brackets `()[]{}` are balanced and properly nested, and `false`
otherwise — one lowercase verdict per line, in input order. Every
other character is ignored, wherever it stands.

The program works on raw bytes and never decodes text: in UTF-8 no
byte of a multi-byte character can equal an ASCII bracket byte, so
emoji, wide brackets, a byte-order mark and NUL bytes are ignored
for free. `bytes.translate` strips everything except the six
brackets and LF at C speed, lines are split on LF only (so U+2028
and friends never split a line, and empty first/last lines survive),
and each line is checked with an explicit stack — no recursion, so
nests 10,800 brackets deep are fine. Odd bracket counts fail
without a scan, and verdicts of short lines are cached, which keeps
a 500,000-line file well inside its time cap.

## Run

```sh
python3 -P -s main.py   # reads $MAKEFUN_INPUT_DIR (default /input),
                        # writes the matching .out file to
                        # $MAKEFUN_OUTPUT_DIR (default /output)
```
