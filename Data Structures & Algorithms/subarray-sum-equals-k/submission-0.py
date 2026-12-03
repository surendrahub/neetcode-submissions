class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        running_sum = 0 
        freq = {0:1}
        count = 0 
        for i in range(len(nums)):
            running_sum +=nums[i]
            if running_sum-k in freq:
                count +=freq[running_sum-k]
            freq[running_sum] = freq.get(running_sum,0)+1 
        return count 