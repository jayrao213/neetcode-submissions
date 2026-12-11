class Solution:
    def isValid(self, s: str) -> bool:
        lst = []
        for char in s:
            if char == '(' or char == '[' or char == '{':
                lst.append(char)
            elif char == ')' and lst[-1] != '(':
                return False
            elif char == ']' and lst[-1] != '[':
                return False  
            elif char == '}' and lst[-1] != '{':
                return False
            else: lst.pop()
        return True

            