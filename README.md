# Best One Line of Python

[![Competition](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Entry rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/littlepxyek-crypto/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Entry reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/littlepxyek-crypto/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python, 54 characters, entered in the make.fun bounty "Best One Line of Python":

```python
print(list(map(list, zip(*[iter('abcdefghij')] * 3))))
```

Run it and it prints `[['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]` — a sequence chunked into groups of three, with no loop, no imports and no slicing arithmetic. The trick is iterator sharing: `[iter(s)] * 3` builds a list holding the *same* iterator three times, so when `zip` pulls one item from each of its three arguments it is really pulling three consecutive items from one stream. Each zip step therefore emits the next group of three, in order. It is the standard idiom for batching any iterable — API pages, file records, sensor readings — compressed into a single expression.

`main.py` (a single file, Python standard library only) validates the line against the contest gate (UTF-8, 1 to 500 characters, a single line, and valid Python syntax) and writes it to `entry.txt` in the output directory, byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
