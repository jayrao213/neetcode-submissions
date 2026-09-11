class Solution:
    def isValid(self, s: str) -> bool:
        conversion = {")": "(", "]": "[", "}": "{"}
        stack = []
        for c in s:
            if c in conversion:
                if stack and stack[-1] == conversion[c]:
                    stack.pop()
                else: 
                    return False
            else:
                stack.append(c)
        return True if not stack else False

            
                

        
            