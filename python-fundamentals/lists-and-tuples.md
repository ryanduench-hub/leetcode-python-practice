# Lists & Tuples

## Lists (`list`) — Mutable, Ordered Sequences
```python
prices = [10, 1, 5, 6, 7, 1]
first = prices[0]          # Indexing (0-based)
top_two = prices[:2]       # Slicing
prices.append(4)           # O(1) append to end
sorted_copy = sorted(prices, reverse=True)
```

## Tuples (`tuple`) — Immutable, Comparable Pairs
Python compares tuples left-to-right, which is critical when pushing `(priority, item)` into `heapq`:
```python
import heapq

heap = []
heapq.heappush(heap, (3, "SKU-A"))  # Ordered by count (3) first
smallest = heapq.heappop(heap)
```

## Watch Out For
- Always create nested lists with a comprehension (`[[] for _ in range(n)]`), never `[[]] * n`.
