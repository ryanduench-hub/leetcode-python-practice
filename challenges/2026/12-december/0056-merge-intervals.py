"""
56. Merge Intervals (Medium)
Pattern: intervals
Approach: Sort by Start Time + Single-Pass Merge
Complexity: Time O(n log n) | Space O(n)
Business Parallel: Merging overlapping crew shifts, calendar bookings, or billing periods
Link: https://leetcode.com/problems/merge-intervals/
Notes: Sort by start time so overlapping intervals sit adjacent; use max(last_end, end) to preserve nested intervals like [1,10] + [2,5].
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # 1. Sort all intervals by their start time
        intervals.sort(key=lambda interval: interval[0])

        # 2. Initialize our merged list with the very first interval
        merged = [intervals[0]]

        # 3. Walk through every remaining interval one by one
        for start, end in intervals[1:]:
            # Grab the end time of the most recent interval in merged
            last_end = merged[-1][1]

            # 4. If current interval overlaps (or touches) the last one, merge them
            if start <= last_end:
                merged[-1][1] = max(last_end, end)
            # 5. Otherwise, no overlap — add it as a separate interval
            else:
                merged.append([start, end])

        # 6. Return the consolidated non-overlapping intervals
        return merged
