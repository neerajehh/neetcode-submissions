class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS = len(grid),len(grid[0])
        islands = 0 
        visit = set()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        def bfs(r,c): 
            q = deque()
            visit.add((r,c))
            q.append([r,c])
            while q: 
                r,c = q.popleft()
                for dr,dc in directions: 
                    if (r+dr)  in range(ROWS) and (c+dc)  in range(COLS) and grid[dr+r][dc+c] == "1" and ((dr+r,dc+c) not in visit ) : 
                        visit.add((dr+r,dc+c))
                        q.append([dr+r,dc+c])
                        


            




        for r in range(ROWS): 
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visit:
                    islands+=1
                    bfs(r,c)
        return islands 


