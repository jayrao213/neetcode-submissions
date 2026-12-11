class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        int_stack = []

        for token in tokens:
            if token.isdigit():
                int_stack.append(int(token))
            elif token == '+':
                new = 0
                while int_stack:
                    new = new + int_stack.pop()
                int_stack.append(new)   
            elif token == '-':
                new = 0
                while int_stack:
                    new = new - int_stack.pop()
                int_stack.append(new)   
            elif token == '*':
                new = 1
                while int_stack:
                    new = new * int_stack.pop()
                int_stack.append(new)   
            elif token == '/':
                new = 1
                while int_stack:
                    new = new // int_stack.pop()
                int_stack.append(new)   

        return int_stack.pop()
