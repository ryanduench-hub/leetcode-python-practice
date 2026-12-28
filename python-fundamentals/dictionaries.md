# Dictionaries (`dict`)

## Frequency Counting Pattern
```python
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
```
- `.get(key, 0)` safely defaults missing keys to `0` instead of raising `KeyError`.
- `.items()` iterates over `(key, value)` pairs cleanly.

## Sorting Keys by Their Value
```python
top_keys = sorted(counts.keys(), key=counts.get, reverse=True)
```

## Shortcut: `collections.Counter`
```python
from collections import Counter

counts = Counter(items)
```
