class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0]*len(temperatures)
        stack = []
        for i,ch in enumerate(temperatures):
            while stack and ch>temperatures[stack[-1]]:
                previous_val = stack.pop()
                ans[previous_val] = i-previous_val
            stack.append(i)
        return ans 