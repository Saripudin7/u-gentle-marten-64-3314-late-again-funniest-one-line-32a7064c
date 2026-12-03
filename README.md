# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Saripudin7/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Saripudin7/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

Entry for the [make.fun](https://make.fun) competition
**u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c**
— one original line, the funniest excuse for being late to work.

Repository: [Saripudin7/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://github.com/Saripudin7/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

## The entry

> Sorry I'm late — my houseplants unionised overnight and refused to release my keys until I watered them.

104 characters, one line. The premise dodges the field's usual suspects
(alarm, traffic, dog): the houseplants have unionised and are holding the
keys hostage — said with a straight face, the way someone would actually
tell it to a boss.

## How it works

`main.py` writes the entry to `<output_dir>/entry.txt` (default `/output`,
the grader's sandbox path). Before writing it validates the entry against
the gate in `RULES.txt`:

- UTF-8 text, 1 to 159 characters
- not only white space
- exactly one line (no `\n` or `\r`)

The program is fully deterministic: the same entry is written on every
run, so repeated runs produce byte-identical output.

## Run locally

```sh
MAKEFUN_OUTPUT=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
