"""
347. Top K Frequent Elements (Medium)
Pattern: heaps
Approach: Frequency Dictionary + Min-Heap (heapq)
Complexity: Time O(n log k) | Space O(n)
Business Parallel: Top-K leaderboards, best-selling SKUs, and streaming event ranking
Link: https://leetcode.com/problems/top-k-frequent-elements/
Notes: Compared Sorting O(n log n), Min-Heap O(n log k), and Bucket Sort O(n); chose Min-Heap for practical streaming/leaderboard familiarity.
Synced via: Antigravity Hub (antigravity)
"""

import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Count how many times each number appears
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        # 2. Keep a min-heap (VIP leaderboard) holding at most the top k items
        heap = []
        for num, count in counts.items():
            # Push (count, num) so Python compares by frequency first
            heapq.heappush(heap, (count, num))

            # If leaderboard exceeds k spots, evict the lowest count
            if len(heap) > k:
                heapq.heappop(heap)

        # 3. Extract just the numbers from the surviving (count, num) pairs
        result = []
        for count, num in heap:
            result.append(num)

        return result
