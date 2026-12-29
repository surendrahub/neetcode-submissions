class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)//3
        from collections import Counter 
        freq = Counter(nums)
        result = []
        for i in nums :
            if freq[i]> n :
                result.append(i)
            del freq[i] 
        return result 