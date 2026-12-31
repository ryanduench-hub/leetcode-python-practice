"""
1. Two Sum (Easy)
Pattern: hash-maps
Approach: One-Pass Hash Map Complement Lookup
Complexity: Time O(n) | Space O(n)
Business Parallel: Accounting and payment reconciliation (matching two line items or partial payments to an exact total)
Link: https://leetcode.com/problems/two-sum/
Notes: Use enumerate(nums) for clean (index, value) loops; check needed in seen before inserting seen[num] = i so an element never pairs with itself.
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 1. Create a dictionary mapping each seen number -> its index
        seen = {}

        # 2. Loop through nums getting both the index (i) and value (num)
        for i, num in enumerate(nums):
            # 3. Calculate the partner value needed to reach target
            needed = target - num

            # 4. If we've already seen that partner, return both indexes
            if needed in seen:
                return [seen[needed], i]

            # 5. Otherwise, record the current number and its index for later
            seen[num] = i
