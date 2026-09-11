class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {')': '(', ']': '[', '}': '{'}
        stack = []

        for c in s:
            if c in hash_map:
                if not stack:
                    return False
                last = stack.pop()
                if hash_map[c] != last:
                    return False
            else:
                stack.append(c)

        return True if not stack else False
