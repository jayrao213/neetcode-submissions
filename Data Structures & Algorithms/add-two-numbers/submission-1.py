class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # A 'dummy' head makes it easier to return the head of the result list
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        # Continue if there is a node in l1, l2, OR a carry still exists
        while l1 or l2 or carry:
            # Get values (0 if the list has ended)
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # Calculate sum and carry
            total = val1 + val2 + carry
            carry = total // 10
            new_val = total % 10

            # Create the next node
            curr.next = ListNode(new_val)
            
            # Move pointers forward
            curr = curr.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next
            
            

