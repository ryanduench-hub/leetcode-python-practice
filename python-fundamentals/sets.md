# Sets (`set`)

## Core Operations (`O(1)` average)
```python
active = set()
active.add(10)          # Insert
10 in active            # Fast membership check -> True
active.discard(10)      # Safe remove (no error if missing)
```

## Common Uses
- Deduplicating customer/order IDs
- Toggling active flags (if in set -> remove; else -> add)
- Fast set math: intersection (`a & b`), union (`a | b`), difference (`a - b`)
