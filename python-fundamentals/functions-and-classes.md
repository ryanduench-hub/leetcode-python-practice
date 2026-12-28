# Functions & Classes

## LeetCode / NeetCode Class Template
```python
class Solution:
    def methodName(self, nums: list[int]) -> int:
        # 1. Step-by-step comments keep logic organized
        return 0
```
- `self` refers to the instance of `Solution`.
- Type hints (`nums: list[int] -> int`) document expected input/output shapes.

## Useful Built-ins & Standard Library Helpers
- `min(a, b)`, `max(a, b)`, `sorted(iterable, key=..., reverse=...)`
- `math.isqrt(n)` — exact integer square root without floating-point precision loss
- `heapq.heappush` / `heapq.heappop` — built-in Min-Heap (Priority Queue)
