class Solution:
    def isValid(self, s: str) -> bool:
        lst = []
        for char in s:
            if char == '(' or char == '[' or char == '{':
                lst.append(char)
            elif lst and char == ')' and lst[-1] != '(':
                return False
            elif lst and char == ']' and lst[-1] != '[':
                return False  
            elif lst and char == '}' and lst[-1] != '{':
                return False
            elif lst:
                lst.pop()
            else:
                return False
        return True

            