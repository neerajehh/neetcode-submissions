class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l = 0 
        r = len(matrix) - 1 
        while l<r: 
            top = l 
            bot = r 
            for i in range(r-l): 
             top_left = matrix[top][l+i]
             matrix[top][l+i] = matrix[bot-i][l]
             matrix[bot-i][l] = matrix[bot][r-i]
             matrix[bot][r-i] = matrix[top+i][r]
             matrix[top+i][r] = top_left
            l+=1
            r-=1        