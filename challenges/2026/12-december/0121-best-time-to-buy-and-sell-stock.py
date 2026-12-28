"""
121. Best Time to Buy and Sell Stock (Easy)
Pattern: arrays
Approach: Single-Pass Min/Max Tracking
Complexity: Time O(n) | Space O(1)
Business Parallel: Time-series min/max tracking, margin windows, and price alerting
Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Notes: Track running lowest buy price while updating best profit in one pass; avoids O(n^2) timeout and time-traveling after peaks.
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 1. Initialize profit to 0 and min_cost to the first price
        profit = 0
        min_cost = prices[0]

        # 2. Iterate through the price array one day at a time
        for price in prices:
            # 3. Check profit if we sell today; keep it if it beats our best so far
            potential_profit = price - min_cost
            if potential_profit > profit:
                profit = potential_profit

            # 4. Check if today's price is a new lower buy price for future days
            if price < min_cost:
                min_cost = price

        # 5. Return the best profit after checking every day
        return profit
