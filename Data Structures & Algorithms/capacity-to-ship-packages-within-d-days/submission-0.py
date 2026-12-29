class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left =max(weights)
        right = sum(weights)
        res = 0
        def can_ship(mid):
            used = 1
            load = 0 
            for i in weights:
                if load + i > mid :
                    load = i 
                    used += 1
                else :
                    load +=i
            return used <= days 
        while left <= right :
            mid = left + (right-left)//2 
            if can_ship(mid):
                res = mid 
                right = mid -1 
            else:
                left = mid+1 
        return res
        