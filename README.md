# leetcode-python-practice

Daily Python programming challenges, algorithm explanations, data structures, and practical coding exercises—with an emphasis on transferable software, analytics, and business-infrastructure patterns.

**Progress:** 17 solved — **6** Easy | **9** Medium | **2** Hard

## Solved Challenges

| # | Problem | Difficulty | Pattern | Approach | Complexity | Business Parallel | Solution |
| ---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | hash-maps | One-Pass Hash Map Complement Lookup | `O(n) / O(n)` | Accounting and payment reconciliation (matching two line items or partial payments to an exact total) | [Python](./challenges/2026/12-december/0001-two-sum.py) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | linked-lists | Linked List Traversal + Dummy Head + Carry Math | `O(max(m, n)) / O(max(m, n))` | Streaming arbitrary-precision numeric/ledger addition and linked-list pointer manipulation (foundation for LRU Cache) | [Python](./challenges/2026/12-december/0002-add-two-numbers.py) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding Window + Hash Map | — | `—` | — | [Python](./challenges/2027/01-january/0003-longest-substring-without-repeating-characters.py) |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | intervals | Sort by Start Time + Single-Pass Merge | `O(n log n) / O(n)` | Merging overlapping crew shifts, calendar bookings, or billing periods | [Python](./challenges/2026/12-december/0056-merge-intervals.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | arrays | Single-Pass Min/Max Tracking | `O(n) / O(1)` | Time-series min/max tracking, margin windows, and price alerting | [Python](./challenges/2026/12-december/0121-best-time-to-buy-and-sell-stock.py) |
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | tries | TrieNode Dict + End-of-Word Flag | `O(L) / O(total chars)` | Instant autocomplete, typeahead search bars, and CRM/SKU prefix lookup | [Python](./challenges/2026/12-december/0208-implement-trie-prefix-tree.py) |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | tries | Trie + Recursive DFS Wildcard Branching | `O(L) avg / O(26^d * L) worst / O(total chars)` | Wildcard and fuzzy SKU/catalog/filter matching (e.g., SKU-20.-PRO) | [Python](./challenges/2026/12-december/0211-design-add-and-search-words-data-structure.py) |
| 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | binary-search | Binary Search (Lower Bound) | `O(log n) / O(1)` | Finding the exact commit (git bisect), pipeline run, or date where bad data or bugs first started appearing in O(log n) checks | [Python](./challenges/2027/01-january/0278-first-bad-version.py) |
| 319 | [Bulb Switcher](https://leetcode.com/problems/bulb-switcher/) | Medium | math | Integer Square Root (Odd Factor Count) | `O(1) / O(1)` | Spotting scale constraints early before writing brute-force simulations | [Python](./challenges/2026/12-december/0319-bulb-switcher.py) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | heaps | Frequency Dictionary + Min-Heap (heapq) | `O(n log k) / O(n)` | Top-K leaderboards, best-selling SKUs, and streaming event ranking | [Python](./challenges/2026/12-december/0347-top-k-frequent-elements.py) |
| 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | Difference Arrays | — | `—` | — | [Python](./challenges/2026/12-december/1094-car-pooling.py) |
| 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | Easy | Graph Theory | — | `—` | — | [Python](./challenges/2026/12-december/1791-find-center-of-star-graph.py) |
| 2053 | [Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | Easy | Hash Map + Frequency Counting | — | `—` | — | [Python](./challenges/2026/12-december/2053-kth-distinct-string-in-an-array.py) |
| 2260 | [Minimum Consecutive Cards to Pick Up](https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/) | Medium | Hash Map + Sliding Window | — | `—` | — | [Python](./challenges/2027/01-january/2260-minimum-consecutive-cards-to-pick-up.py) |
| 2301 | [Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement/) | Hard | hash-maps | Hash Map of Sets (defaultdict) + Sliding Window | `O(N * M) / O(E)` | Fuzzy/OCR/leetspeak matching and messy customer/invoice text normalization | [Python](./challenges/2026/12-december/2301-match-substring-after-replacement.py) |
| 3530 | [Maximum Profit from Valid Topological Order in DAG](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/) | Hard | Dynamic Programming | — | `—` | — | [Python](./challenges/2026/12-december/3530-maximum-profit-from-valid-topological-order-in-dag.py) |
| 3842 | [Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs/) | Easy | hash-maps | Frequency Dictionary (Odd Count Filter) | `O(n log n) / O(n)` | Active-state tracking, feature flag toggling, and paired transaction reconciliation | [Python](./challenges/2026/12-december/3842-toggle-light-bulbs.py) |

## Repository Structure

- `challenges/YYYY/MM-month/` — Daily accepted solutions with numbered step-by-step comments and complexity notes
- `concepts/` — Pattern guides ([Arrays](./concepts/arrays.md), [Hash Maps & Sets](./concepts/hash-maps-and-sets.md), [Prefix Sums](./concepts/prefix-sums.md), [Difference Arrays](./concepts/difference-arrays.md), [Greedy Algorithms](./concepts/greedy-algorithms.md), [Sorting & Searching](./concepts/sorting-and-searching.md))
- `python-fundamentals/` — Practical Python syntax references ([Lists & Tuples](./python-fundamentals/lists-and-tuples.md), [Dictionaries](./python-fundamentals/dictionaries.md), [Sets](./python-fundamentals/sets.md), [Functions & Classes](./python-fundamentals/functions-and-classes.md))
- `progress/` — Ongoing [Learning Log](./progress/learning-log.md)

---
_Auto-synced from **Antigravity Hub** (Supabase Postgres)._
