"""
211. Design Add and Search Words Data Structure (Medium)
Pattern: tries
Approach: Trie + Recursive DFS Wildcard Branching
Complexity: Time O(L) avg / O(26^d * L) worst | Space O(total chars)
Business Parallel: Wildcard and fuzzy SKU/catalog/filter matching (e.g., SKU-20.-PRO)
Link: https://leetcode.com/problems/design-add-and-search-words-data-structure/
Notes: Direct sequel to #208. Reuses TrieNode and insert logic, adding nested recursive DFS over curr.children.values() when encountering '.' wildcard.
Synced via: Antigravity Hub (antigravity)
"""

class TrieNode:
    def __init__(self):
        # Maps each character ('a'-'z') to its next child TrieNode
        self.children = {}
        # Marks whether a complete inserted word ends at this node
        self.is_end = False


class WordDictionary:
    def __init__(self):
        # 1. Start with a single empty root node (same as #208!)
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        # 2. Insert word character by character (identical to Trie.insert!)
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def search(self, word: str) -> bool:
        # 3. Recursive helper (DFS) starting from character `index` at `node`
        def dfs(index: int, node: TrieNode) -> bool:
            curr = node

            # 4. Walk through the remaining characters of word
            for i in range(index, len(word)):
                ch = word[i]

                # 5. Wildcard '.' — try every possible child branch from curr
                if ch == ".":
                    for child in curr.children.values():
                        if dfs(i + 1, child):
                            return True
                    # None of the branches matched the rest of the word
                    return False

                # 6. Normal letter — follow the exact character path (same as #208!)
                else:
                    if ch not in curr.children:
                        return False
                    curr = curr.children[ch]

            # 7. Reached the end of word — True only if a complete word ends here
            return curr.is_end

        # 8. Kick off DFS from index 0 at the root
        return dfs(0, self.root)
