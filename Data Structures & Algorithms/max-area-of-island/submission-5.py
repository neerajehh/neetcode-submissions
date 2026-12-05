class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
            ROWS,COLS = len(grid) , len(grid[0])
            visit = set()
            max_area = 0 
            def bfs(r,c):
             visit.add((r,c))
             q = deque()
             q.append([r,c])
             area = 1 
             while q: 
                row,col = q.popleft()
                directions = [[0,1],[1,0],[-1,0],[0,-1]]
                for dr,dc in directions: 
                    if row+dr in range(ROWS) and col + dc in range(COLS) and grid[dr+row][dc+col] == 1 and ((dr+row,dc+col)) not in visit: 
                        visit.add((row+dr,dc+col))
                        q.append((dr+row,dc+col))
                        area+=1
             return area
                



            for r in range(ROWS) : 
             for c in range (COLS) : 
                if (r,c) not in visit and grid[r][c] == 1 : 
                 max_area = max(max_area,bfs(r,c))
            return max_area       