class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        conversion = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in conversion:
                if stack and conversion[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False