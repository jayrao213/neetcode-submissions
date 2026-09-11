class Solution:
    def isValid(self, s: str) -> bool:
        conversion = {')': '(', ']': '[', '}': '{'}
        stack = []
        for char in s:
            if char in conversion:
                if stack and stack[-1] == conversion[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return True if not stack else False

            
                

        
            