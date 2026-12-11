class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return 

        nodes = collections.deque()
        cur = head

        while cur:
            nodes.append(cur)
            cur = cur.next

        cur = nodes.popleft()

        while nodes:
            if nodes:
                cur.next = nodes.pop()
                cur = cur.next

            if nodes:
                cur.next = nodes.popleft()
                cur = cur.next

        cur.next = None
