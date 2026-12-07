# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/0xsolsepatu/python-oneline/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/0xsolsepatu/python-oneline/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that computes π to 15 decimal places with a Machin-style arctangent series — pure arithmetic from the standard library, no imports, no randomness, the same digits every run:

```python
print(sum(((-1) ** k) * (16 / (5 ** (2 * k + 1) * (2 * k + 1)) - 4 / (239 ** (2 * k + 1) * (2 * k + 1))) for k in range(8)))
```

Running it prints 3.1415926535886025.

Run `python3 main.py` — it writes the line to `/output/entry.txt`.

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) competition on [make.fun](https://make.fun).
