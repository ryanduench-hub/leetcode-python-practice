"""
1094. Car Pooling (Medium)
Pattern: Difference Arrays
Link: https://leetcode.com/problems/car-pooling/
Synced via: Antigravity Hub (chatgpt)
"""

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # 1. Create a difference array of size 1001 initialized to 0 (stops 0..1000)
        changes = [0] * 1001

        # 2. Record net passenger changes at each trip's pickup (+num) and dropoff (-num)
        for num, start, end in trips:
            changes[start] += num
            changes[end] -= num

        # 3. Sweep through every stop keeping a running total of passengers on board
        current_passengers = 0
        for delta in changes:
            current_passengers += delta

            # 4. If we ever exceed capacity at any stop, the schedule is impossible
            if current_passengers > capacity:
                return False

        # 5. Completed the entire route without ever exceeding capacity
        return True
