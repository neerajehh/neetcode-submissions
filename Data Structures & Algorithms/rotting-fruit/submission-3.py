class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid),len(grid[0])
        visit = set()
        time,fresh = 0,0
        q = deque()
        def bfs(r,c):
             nonlocal fresh
             if r not in range(ROWS) or c not in range(COLS) or (r,c) in visit or grid[r][c] !=1:
                 return 
             q.append(([r,c]))
             visit.add((r,c))
             fresh-=1

        for r in range(ROWS):
             for c in range(COLS): 
                if grid[r][c] == 2: 
                    q.append([r,c])
                if grid[r][c]==1: 
                    fresh+=1

        while q and fresh>0: 
            for i in range(len(q)): 
                r,c = q.popleft()
                bfs(r+1,c)
                bfs(r-1,c)
                bfs(r,c+1)
                bfs(r,c-1)
            time +=1
        if fresh == 0 : 
            return time 
        return -1

        

        