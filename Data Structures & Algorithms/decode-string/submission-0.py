class Solution:
    def decodeString(self, s: str) -> str:
        current_num = 0 
        current_str = ""
        num_stack = []
        stack = []
        for i in s :
            if i.isdigit():
                current_num = (current_num*10) + int(i)
            elif i == '[':
                num_stack.append(current_num)
                stack.append(current_str)
                current_num = 0 
                current_str = ""
            elif i == ']':
                val = num_stack.pop()
                k = stack.pop()
                ans = val*current_str
                current_str = k + ans 
            else :
                current_str += i 
        return current_str 
        