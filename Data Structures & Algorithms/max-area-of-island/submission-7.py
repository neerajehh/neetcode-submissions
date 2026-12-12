class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set()
        directions = [[0,1],[-1,0],[1,0],[0,-1]]
        res = 0 

        def bfs(r,c): 
            q = deque()
            q.append([r,c])
            visit.add((r,c))
            area = 1 
            while q : 
                r,c = q.popleft()
                for dr,dc in directions: 
                    if (r+dr) in range(ROWS) and (dc+c) in range(COLS) and grid[dr+r][dc+c] == 1 and (dr+r,dc+c) not in visit: 

                     visit.add((dr+r,dc+c))
                     area+=1
                     q.append([dr+r,dc+c])
            return area 


        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 1 and(r,c) not in visit:
                     res =  max(res,bfs(r,c))
        return res
        