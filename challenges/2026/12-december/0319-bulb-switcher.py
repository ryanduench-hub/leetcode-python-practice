"""
319. Bulb Switcher (Medium)
Pattern: math
Approach: Integer Square Root (Odd Factor Count)
Complexity: Time O(1) | Space O(1)
Business Parallel: Spotting scale constraints early before writing brute-force simulations
Link: https://leetcode.com/problems/bulb-switcher/
Notes: Check constraints first (n <= 10^9 rules out simulation). Factors come in pairs except for perfect squares.
Synced via: Antigravity Hub (antigravity)
"""

import math

class Solution:
    def bulbSwitch(self, n: int) -> int:
        # 1. Only perfect squares have an odd number of divisors and remain ON
        # 2. The count of perfect squares <= n is the integer square root of n
        return math.isqrt(n)
