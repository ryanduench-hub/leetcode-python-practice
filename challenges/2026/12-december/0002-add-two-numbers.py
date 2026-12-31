"""
2. Add Two Numbers (Medium)
Pattern: linked-lists
Approach: Linked List Traversal + Dummy Head + Carry Math
Complexity: Time O(max(m, n)) | Space O(max(m, n))
Business Parallel: Streaming arbitrary-precision numeric/ledger addition and linked-list pointer manipulation (foundation for LRU Cache)
Link: https://leetcode.com/problems/add-two-numbers/
Notes: First linked-list problem. Dummy head avoids edge-case head checks; while l1 or l2 or carry handles unequal lengths and trailing carry cleanly with // 10 and % 10.
Synced via: Antigravity Hub (antigravity)
"""

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # 1. Create a dummy head node to simplify building the result, plus a carry tracker
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        # 2. Keep looping while either list has digits left OR there is a leftover carry
        while l1 or l2 or carry:
            # 3. Grab current digits (default to 0 if a list has already ended)
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # 4. Do column addition and split into the new carry and single digit
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            # 5. Create the new digit node and move our builder pointer forward
            curr.next = ListNode(digit)
            curr = curr.next

            # 6. Move l1 and l2 forward if they haven't hit None yet
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        # 7. Return the real start of the result list (skipping the dummy placeholder)
        return dummy.next
