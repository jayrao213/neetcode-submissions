class Solution:
    def isPalindrome(self, s: str) -> bool:
        stack1 = []
        stack2 = []

        for i in range(len(s)):
            if s[i].isdigit():
                return False
            if s[i].isalpha():
                new_c = s[i].lower()
                stack1.append(new_c)
            if s[len(s) - 1 - i].isalpha():
                new_c = s[len(s) - 1 - i].lower()
                stack2.append(new_c)

        return stack1 == stack2