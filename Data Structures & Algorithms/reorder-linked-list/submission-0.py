class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head: return
        
        # 1. Put all nodes in a deque for easy access to both ends
        nodes = collections.deque()
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next
        
        # 2. Rebuild the list
        curr = nodes.popleft() # Start with the head
        
        while nodes:
            # Pop from the right (the end of the original list)
            if nodes:
                curr.next = nodes.pop()
                curr = curr.next
            
            # Pop from the left (the start of the original list)
            if nodes:
                curr.next = nodes.popleft()
                curr = curr.next
        
        # 3. CRITICAL: Set the last node's next to None to prevent cycles
        curr.next = None
    


        