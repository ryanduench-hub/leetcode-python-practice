"""
3842. Toggle Light Bulbs (Easy)
Pattern: hash-maps
Approach: Frequency Dictionary (Odd Count Filter)
Complexity: Time O(n log n) | Space O(n)
Business Parallel: Active-state tracking, feature flag toggling, and paired transaction reconciliation
Link: https://leetcode.com/problems/toggle-light-bulbs/
Notes: Reused odd/even toggle insight with a frequency dictionary (.get() and .items()).
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # 1. Count how many times each bulb was toggled
        counts = {}
        for bulb in bulbs:
            counts[bulb] = counts.get(bulb, 0) + 1

        # 2. Keep only bulbs toggled an odd number of times
        on_bulbs = []
        for bulb, count in counts.items():
            if count % 2 == 1:
                on_bulbs.append(bulb)

        # 3. Sort ascending and return
        return sorted(on_bulbs)
