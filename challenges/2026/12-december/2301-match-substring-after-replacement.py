"""
2301. Match Substring After Replacement (Hard)
Pattern: hash-maps
Approach: Hash Map of Sets (defaultdict) + Sliding Window
Complexity: Time O(N * M) | Space O(E)
Business Parallel: Fuzzy/OCR/leetspeak matching and messy customer/invoice text normalization
Link: https://leetcode.com/problems/match-substring-after-replacement/
Notes: Mappings are one-way (sub -> s) with at most one replacement per character. defaultdict(set) gives O(1) lookup and break short-circuits on the first mismatch.
Synced via: Antigravity Hub (antigravity)
"""

from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # 1. Build a lookup map: old_char -> set of allowed replacement chars
        allowed = defaultdict(set)
        for old_c, new_c in mappings:
            allowed[old_c].add(new_c)

        # 2. Slide a window of length m across string s
        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            matched = True

            # 3. Compare each character in the current window against sub
            for j in range(m):
                sub_c = sub[j]
                s_c = s[start + j]

                # Valid only if identical OR sub_c is allowed to become s_c
                if s_c != sub_c and s_c not in allowed[sub_c]:
                    matched = False
                    break

            # 4. If every character in this window matched, return True immediately
            if matched:
                return True

        # 5. No window in s matched sub
        return False
