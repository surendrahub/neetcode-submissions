class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count  =0 
        seen = set(nums)
        for i in seen :
            if i-1 in seen :
                continue 
            current_num =i
            count = 1 
            while current_num +1 in seen :
                count +=1 
                current_num +=1 
            max_count = max(count,max_count)
        return max_count
        