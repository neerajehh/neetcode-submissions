class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set ()
        islands = 0 
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        def bfs(r,c): 
            q = deque()
            q.append([r,c])
            visit.add((r,c))
            while q:
             r,c = q.popleft()
             for dr,dc in directions: 
                if (r+dr) in range(ROWS) and (dc+c) in range(COLS)and (dr+r,dc+c) not in visit and grid[dr+r][dc+c] == "1" :
                    q.append([dr+r,dc+c])
                    visit.add((dr+r,dc+c))




        for r in range(ROWS): 
            for c in range(COLS):
                 if grid[r][c] == "1" and (r,c) not in visit: 
                    islands+=1 
                    bfs(r,c)
        return islands



        