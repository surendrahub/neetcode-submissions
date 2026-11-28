class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens :
                if i == '+':
                    b = int(stack.pop())
                    a = int(stack.pop())
                    stack.append(a+b)
                elif i == '-':
                    b = int(stack.pop())
                    a = int(stack.pop())
                    stack.append(a-b)
                elif i == '*':
                    b = int(stack.pop())
                    a = int(stack.pop())
                    stack.append(a*b)
                elif i =='/':
                    b = int(stack.pop())
                    a = int(stack.pop())
                    result = int(a/b)
                    stack.append(result)
                else:
                    stack.append(int(i))
        return stack[-1]
                 

        