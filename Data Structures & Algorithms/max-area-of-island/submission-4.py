class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS , COLS = len(grid),len(grid[0])
        visit = set()
        max_area = 0 
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        def bfs(r,c):
            q = deque()
            area = 1 
            visit.add((r,c))
            q.append([r,c])
            while q: 
             r,c = q.popleft()
             for dr,dc in directions: 
                if(dr+r) in range(ROWS) and (dc+c) in range(COLS) and ((dr+r,dc+c)) not in visit and grid[dr+r][dc+c] == 1 : 
                    area+=1
                    visit.add((dr+r,dc+c))
                    q.append([dr+r,dc+c])
            return area 

        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 1 and ((r,c)) not in visit: 
                   
                    max_area = max(bfs(r,c),max_area)
        return max_area