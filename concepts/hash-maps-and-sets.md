# Hash Maps & Sets

## Core Idea
Hash maps (`dict`) and hash sets (`set`) provide `O(1)` average-time lookups, inserts, and deletes—eliminating repeated linear scans.

## Key Patterns
- **Frequency Counting:** `counts[x] = counts.get(x, 0) + 1`
- **Membership / Deduplication:** Track seen IDs or toggle active states using a `set`.
- **Hash Map + Heap:** Count frequencies first, then maintain a size-`k` min-heap (`heapq`) for Top-K ranking.

## Business & Analytics Parallels
- Transaction reconciliation, duplicate detection, and active-state/feature-flag tracking
- Top-selling SKU rankings, customer frequency rollups, and log aggregation

## Completed Examples
- [#3842 Toggle Light Bulbs](../challenges/2026/12-december/3842-toggle-light-bulbs.py)
- [#347 Top K Frequent Elements](../challenges/2026/12-december/0347-top-k-frequent-elements.py)
