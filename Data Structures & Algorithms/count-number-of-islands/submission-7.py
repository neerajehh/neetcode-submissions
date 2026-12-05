class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: 
            return 0 
        ROWS,COLS = len(grid),len(grid[0])
        visit = set()
        islands = 0 
        def bfs(r,c):
             q = deque()
             visit.add((r,c))
             q.append([r,c])
             while q: 
                row,col = q.popleft()
                directions = [[0,1],[0,-1],[1,0],[-1,0]]
                for dr,dc in directions:
                    if row+dr in range(ROWS) and col+dc in range(COLS) and (row+dr,col+dc) not in visit and grid[dr+row][dc+col] == "1":
                        q.append([row+dr,col+dc])
                        visit.add((dr+row,dc+col))



        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == "1" and (r,c) not in visit: 
                    islands+=1
                    bfs(r,c)
        return islands 
