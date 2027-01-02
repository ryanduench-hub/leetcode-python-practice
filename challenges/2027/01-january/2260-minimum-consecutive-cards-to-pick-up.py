"""
2260. Minimum Consecutive Cards to Pick Up (Medium)
Pattern: Hash Map + Sliding Window
Link: https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/
Synced via: Antigravity Hub (iphone-shortcut)
"""

class Solution:
    def minimumCardPickup(self, cards: list[int]) -> int:
        # 1. Track each card value's most recent index and the shortest valid window
        last_seen = {}
        min_len = float("inf")

        # 2. Scan the cards once, checking if we have seen the current card before
        for i, card in enumerate(cards):
            # 3. If seen earlier, update the minimum consecutive pickup length
            if card in last_seen:
                min_len = min(min_len, i - last_seen[card] + 1)

            # 4. Always store the latest index so future matches have the smallest gap
            last_seen[card] = i

        # 5. Return -1 if no duplicate card existed, otherwise the shortest length found
        return -1 if min_len == float("inf") else min_len
