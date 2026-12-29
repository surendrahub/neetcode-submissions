class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        left = 0 
        right = row*col -1 
        while left<=right :
            mid = left +(right-left)//2 
            r = mid//col
            c = mid%col
            ans = matrix[r][c]
            if ans == target :
                return True 
            elif ans > target :
                right = mid -1 
            else :
                left = mid +1 
        return False 
        