# Learning Log

Chronological log of completed challenges, key takeaways, and real-world parallels.

| Date (UTC) | Problem | Difficulty | Pattern | Key Takeaway | Solution |
| :--- | :--- | :---: | :--- | :--- | :---: |
| 2027-01-02 | #2260 Minimum Consecutive Cards to Pick Up | Medium | Hash Map + Sliding Window |  | [Code](../challenges/2027/01-january/2260-minimum-consecutive-cards-to-pick-up.py) |
| 2027-01-02 | #3 Longest Substring Without Repeating Characters | Medium | Sliding Window + Hash Map |  | [Code](../challenges/2027/01-january/0003-longest-substring-without-repeating-characters.py) |
| 2027-01-01 | #278 First Bad Version | Easy | binary-search | Constraint n <= 2^31 - 1 requires O(log n) binary search (~31 checks max). Set right = mid when bad so mid is preserved as a candidate; left = mid + 1 when good. | [Code](../challenges/2027/01-january/0278-first-bad-version.py) |
| 2026-12-31 | #2 Add Two Numbers | Medium | linked-lists | First linked-list problem. Dummy head avoids edge-case head checks; while l1 or l2 or carry handles unequal lengths and trailing carry cleanly with // 10 and % 10. | [Code](../challenges/2026/12-december/0002-add-two-numbers.py) |
| 2026-12-31 | #1 Two Sum | Easy | hash-maps | Use enumerate(nums) for clean (index, value) loops; check needed in seen before inserting seen[num] = i so an element never pairs with itself. | [Code](../challenges/2026/12-december/0001-two-sum.py) |
| 2026-12-31 | #1791 Find Center of Star Graph | Easy | Graph Theory |  | [Code](../challenges/2026/12-december/1791-find-center-of-star-graph.py) |
| 2026-12-31 | #2301 Match Substring After Replacement | Hard | hash-maps | Mappings are one-way (sub -> s) with at most one replacement per character. defaultdict(set) gives O(1) lookup and break short-circuits on the first mismatch. | [Code](../challenges/2026/12-december/2301-match-substring-after-replacement.py) |
| 2026-12-31 | #211 Design Add and Search Words Data Structure | Medium | tries | Direct sequel to #208. Reuses TrieNode and insert logic, adding nested recursive DFS over curr.children.values() when encountering '.' wildcard. | [Code](../challenges/2026/12-december/0211-design-add-and-search-words-data-structure.py) |
| 2026-12-31 | #208 Implement Trie (Prefix Tree) | Medium | tries | First custom multi-class OOP design problem (TrieNode + Trie). O(L) lookup independent of total stored words; search checks curr.is_end while startsWith returns True. | [Code](../challenges/2026/12-december/0208-implement-trie-prefix-tree.py) |
| 2026-12-30 | #56 Merge Intervals | Medium | intervals | Sort by start time so overlapping intervals sit adjacent; use max(last_end, end) to preserve nested intervals like [1,10] + [2,5]. | [Code](../challenges/2026/12-december/0056-merge-intervals.py) |
| 2026-12-30 | #2053 Kth Distinct String in an Array | Easy | Hash Map + Frequency Counting |  | [Code](../challenges/2026/12-december/2053-kth-distinct-string-in-an-array.py) |
| 2026-12-30 | #1094 Car Pooling | Medium | Difference Arrays |  | [Code](../challenges/2026/12-december/1094-car-pooling.py) |
| 2026-12-29 | #3530 Maximum Profit from Valid Topological Order in DAG | Hard | Dynamic Programming |  | [Code](../challenges/2026/12-december/3530-maximum-profit-from-valid-topological-order-in-dag.py) |
| 2026-12-28 | #121 Best Time to Buy and Sell Stock | Easy | arrays | Track running lowest buy price while updating best profit in one pass; avoids O(n^2) timeout and time-traveling after peaks. | [Code](../challenges/2026/12-december/0121-best-time-to-buy-and-sell-stock.py) |
| 2026-12-28 | #319 Bulb Switcher | Medium | math | Check constraints first (n <= 10^9 rules out simulation). Factors come in pairs except for perfect squares. | [Code](../challenges/2026/12-december/0319-bulb-switcher.py) |
| 2026-12-28 | #347 Top K Frequent Elements | Medium | heaps | Compared Sorting O(n log n), Min-Heap O(n log k), and Bucket Sort O(n); chose Min-Heap for practical streaming/leaderboard familiarity. | [Code](../challenges/2026/12-december/0347-top-k-frequent-elements.py) |
| 2026-12-28 | #3842 Toggle Light Bulbs | Easy | hash-maps | Reused odd/even toggle insight with a frequency dictionary (.get() and .items()). | [Code](../challenges/2026/12-december/3842-toggle-light-bulbs.py) |

---
_Auto-updated by **Antigravity Hub**._
