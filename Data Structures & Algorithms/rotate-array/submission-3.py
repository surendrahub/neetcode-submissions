class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k%n 
        def Rotate(nums,left,right):
            while left < right :
                nums[left],nums[right] = nums[right],nums[left]
                left +=1 
                right -=1 
            return nums
        Rotate(nums,0,n-1)
        Rotate(nums,0,k-1)
        Rotate(nums,k,n-1)
        return nums 