class Solution:
    def isValid(self, s: str) -> bool:
        freq = {'}':'{',']':'[',')':'('}
        stack = []
        for ch in s :
            if ch in '{[(':
                stack.append(ch)
            else :
                if not stack :
                    return False 
                if stack.pop() != freq[ch]:
                    return False 
        return True if len(stack) ==0 else False
