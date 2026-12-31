"""
208. Implement Trie (Prefix Tree) (Medium)
Pattern: tries
Approach: TrieNode Dict + End-of-Word Flag
Complexity: Time O(L) | Space O(total chars)
Business Parallel: Instant autocomplete, typeahead search bars, and CRM/SKU prefix lookup
Link: https://leetcode.com/problems/implement-trie-prefix-tree/
Notes: First custom multi-class OOP design problem (TrieNode + Trie). O(L) lookup independent of total stored words; search checks curr.is_end while startsWith returns True.
Synced via: Antigravity Hub (antigravity)
"""

class TrieNode:
    def __init__(self):
        # Maps each character ('a'-'z') to its next child TrieNode
        self.children = {}
        # Marks whether a complete inserted word ends at this node
        self.is_end = False


class Trie:
    def __init__(self):
        # 1. Start with a single empty root node
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # 2. Start at the root and walk through each character in word
        curr = self.root
        for ch in word:
            # Create a new child node if this character path doesn't exist yet
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]

        # 3. Mark the final character node as the end of a complete word
        curr.is_end = True

    def search(self, word: str) -> bool:
        # 4. Walk down the Trie matching every character in word
        curr = self.root
        for ch in word:
            # If any character path is missing, the word does not exist
            if ch not in curr.children:
                return False
            curr = curr.children[ch]

        # 5. Return True only if a complete word actually ends here
        return curr.is_end

    def startsWith(self, prefix: str) -> bool:
        # 6. Walk down the Trie matching every character in prefix
        curr = self.root
        for ch in prefix:
            # If any character path is missing, no word starts with this prefix
            if ch not in curr.children:
                return False
            curr = curr.children[ch]

        # 7. Every prefix character matched — is_end doesn't need to be True
        return True
