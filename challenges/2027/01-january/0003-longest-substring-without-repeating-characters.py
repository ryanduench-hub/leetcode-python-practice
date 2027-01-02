"""
3. Longest Substring Without Repeating Characters (Medium)
Pattern: Sliding Window + Hash Map
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Synced via: Antigravity Hub (iphone-shortcut)
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 1. Track each character's most recent index, window start, and best length
        last_seen = {}
        left = 0
        max_len = 0

        # 2. Expand the right boundary one character at a time
        for right, ch in enumerate(s):
            # 3. If the character repeats inside the active window, jump left past it
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1

            # 4. Record this character's latest position and update the longest window
            last_seen[ch] = right
            max_len = max(max_len, right - left + 1)

        # 5. Return the maximum length of a substring with all unique characters
        return max_len
