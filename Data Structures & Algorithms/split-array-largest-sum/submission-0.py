class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)
        res = 0 
        def can_split(mid):
            load = 0 
            used = 1 
            for i in nums:
                if load + i > mid :
                    load = i 
                    used +=1 
                else :
                    load +=i 
            return used <=k
        while left <= right :
            mid = left + (right-left)//2 
            if can_split(mid):
                res = mid 
                right = mid-1 
            else :
                left = mid +1 
        return res
        