"""
278. First Bad Version (Easy)
Pattern: binary-search
Approach: Binary Search (Lower Bound)
Complexity: Time O(log n) | Space O(1)
Business Parallel: Finding the exact commit (git bisect), pipeline run, or date where bad data or bugs first started appearing in O(log n) checks
Link: https://leetcode.com/problems/first-bad-version/
Notes: Constraint n <= 2^31 - 1 requires O(log n) binary search (~31 checks max). Set right = mid when bad so mid is preserved as a candidate; left = mid + 1 when good.
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # 1. Set search boundaries covering all versions from 1 to n
        left, right = 1, n

        # 2. Keep halving the range until left and right meet on the first bad version
        while left < right:
            # 3. Pick the middle version (halves the remaining search space)
            mid = left + (right - left) // 2

            # 4. If mid is bad, the first bad version is mid or to the left
            if isBadVersion(mid):
                right = mid
            # 5. If mid is good, the first bad version must be strictly to the right
            else:
                left = mid + 1

        # 6. When left == right, we've pinpointed the exact first bad version
        return left
