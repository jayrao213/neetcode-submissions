class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for token in tokens:
            if token not in "+-*/":
                # Handles negative numbers correctly
                stack.append(int(token))
            else:
                # The first pop is the second operand
                r, l = stack.pop(), stack.pop()
                
                if token == '+':
                    stack.append(l + r)
                elif token == '-':
                    stack.append(l - r)
                elif token == '*':
                    stack.append(l * r)
                elif token == '/':
                    stack.append(int(l / r))
                    
        return stack[0]
