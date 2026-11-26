[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

# The Comment Above the Code

Entry for [The Comment Above the Code](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026) on make.fun — one funny, painfully honest line, at most 200 characters, written as if it were the comment a developer left above fragile production code.

## The line

> // Yes, the sleep(500) is the fix. No, nobody knows why. Remove it and every invoice prints twice.

## How it works

`main.py` is deterministic: it writes the fixed line above to `/output/entry.txt` (or to `$ENTRY_OUTPUT` when set, for local testing). No network, no randomness, no clock — the same bytes on every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
