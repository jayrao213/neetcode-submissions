# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur = head
        count = 0

        while cur:
            count += 1
            cur = cur.next

        index = count - n

        cur = head
        count  = 0

        if index == 0:
            cur = cur.next
            return cur

        while cur:
            if count == index - 1:
                cur.next = cur.next.next
                break
            count += 1
            cur = cur.next

        return head