"""
1791. Find Center of Star Graph (Easy)
Pattern: Graph Theory
Link: https://leetcode.com/problems/find-center-of-star-graph/
Synced via: Antigravity Hub (chatgpt)
"""


from typing import List

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:

        # Store the first two edges.
        first_edge = edges[0]
        second_edge = edges[1]

        # Check whether the first endpoint appears
        # in the second edge.
        if first_edge[0] in second_edge:
            return first_edge[0]

        # Otherwise, the second endpoint is the center.
        return first_edge[1]
