class Solution:
    def isValid(self, s: str) -> bool:
        conversion = {")" : "(", "}" : "{", "]" : "["}
        stack = []
        for c in s:
            if c in conversion:
                if stack[-1] == conversion[c] and stack:
                    stack.pop()
                else:
                    return False
            stack.append(c)
        return True
