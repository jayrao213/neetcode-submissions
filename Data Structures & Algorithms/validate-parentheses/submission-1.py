class Solution:
    def isValid(self, s: str) -> bool:
        s = list(s)
        for c in s:
            if c == '(' and s[-1] !=  ')':
                return False
            elif c == '[' and s[-1] !=  ']':
                return False
            elif c == '{' and s[-1] !=  '}':
                return False
            else: s.pop()
        return True
            