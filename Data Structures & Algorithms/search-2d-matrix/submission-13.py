class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0 
        cols = len(matrix[0]) - 1 
        bot = len(matrix) - 1 
        while top<=bot: 
            row = (top+bot) // 2 
            if target<matrix[row][0]: 
                bot = row - 1 
            elif target>matrix[row][cols]: 
                top = row + 1 
            else:
                break 
        l = 0 
        r = len(matrix[0]) - 1 
        while l<=r: 
            mid = (l+r) // 2 
            if matrix[row][mid] == target : 
                return True
            if target > matrix[row][mid]: 
                l = mid+1
            else: 
                r = mid - 1 
        return False 
            
        