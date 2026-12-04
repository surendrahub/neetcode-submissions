class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        freq = {}
        for i ,ch in enumerate(nums):
            if ch in freq:
                if abs(freq[ch]-i) <= k :
                    return True 
            freq[ch] = i 
        return False 
        