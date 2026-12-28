# Sorting & Searching

## Core Idea
Sorting (`O(n log n)`) unlocks clean linear passes (such as merging overlapping intervals) and `O(log n)` binary search. When only the top `k` items are needed, a min-heap (`heapq`) lowers ranking cost to `O(n log k)`.

## Business & Analytics Parallels
- Merging overlapping calendar slots, staff shifts, or subscription billing windows (`#56 Merge Intervals`)
- Top-K customer/SKU leaderboards and fast sorted-index lookups

## Completed Examples
- [#347 Top K Frequent Elements](../challenges/2026/12-december/0347-top-k-frequent-elements.py)
