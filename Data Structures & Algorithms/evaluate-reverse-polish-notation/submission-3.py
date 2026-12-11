class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        int_stack = []

        for token in tokens:
            if token.isdigit():
                int_stack.append(int(token))
            elif token == '+':
                int_stack.append(int_stack.pop() + int_stack.pop())
            elif token == '-':
                int_stack.append(-(int_stack.pop() - int_stack.pop()))
            elif token == '*':
                int_stack.append(int_stack.pop() * int_stack.pop())
            elif token == '/':
                int_stack.append(int(1 / (int_stack.pop() / int_stack.pop())))

        return int_stack.pop()
