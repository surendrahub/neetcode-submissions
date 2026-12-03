class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len = float('inf')
        ans =0 
        left = 0
        for i in range(len(nums)):
            ans +=  nums[i]
            while ans >= target :
                min_len= min(min_len,i-left+1)
                ans -= nums[left]
                left +=1 
        return min_len if min_len !=float('inf') else 0

        