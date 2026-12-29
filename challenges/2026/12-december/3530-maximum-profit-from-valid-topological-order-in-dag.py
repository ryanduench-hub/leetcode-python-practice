"""
3530. Maximum Profit from Valid Topological Order in DAG (Hard)
Pattern: Dynamic Programming
Link: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
Synced via: Antigravity Hub (chatgpt)
"""


from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        # Stage 1: Store each node's prerequisite nodes as a bitmask.
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        # Stage 2: Create DP states for every possible processed-node set.
        dp = [-1] * (1 << n)
        dp[0] = 0

        # Stage 3: Explore each reachable state.
        for mask in range(1 << n):

            # Skip states that cannot be reached.
            if dp[mask] == -1:
                continue

            # The next node will occupy this 1-based position.
            pos = mask.bit_count() + 1

            # Stage 4: Try each node that has not been processed.
            remaining = ((1 << n) - 1) ^ mask

            while remaining:
                # Extract the lowest set bit.
                bit = remaining & -remaining
                v = bit.bit_length() - 1

                # Remove this candidate from the remaining bits.
                remaining ^= bit

                # Check whether all prerequisites are processed.
                if (mask & pre[v]) != pre[v]:
                    continue

                # Stage 5: Add this node to the processed set.
                new_mask = mask | bit

                # Calculate the profit of placing this node next.
                new_profit = dp[mask] + pos * score[v]

                # Keep the best profit for this new state.
                dp[new_mask] = max(dp[new_mask], new_profit)

        # Every node has been processed in the final state.
        return dp[(1 << n) - 1]
