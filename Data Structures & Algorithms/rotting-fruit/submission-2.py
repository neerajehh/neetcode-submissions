class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid),len(grid[0])
        time,fresh = 0 , 0 
        q = deque()
        directions = [[0,1],[-1,0],[1,0],[0,-1]]

        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 2: 
                    q.append([r,c])
                if grid[r][c] == 1: 
                    fresh+=1
        while q and fresh>0: 
            for i in range(len(q)): 
                r,c = q.popleft()
                for dr,dc in directions: 
                  if (r+dr) not in range(ROWS) or (dc+c) not in range(COLS) or grid[r+dr][c+dc] !=1 : 
                    continue 
                  grid[r+dr][c+dc] = 2 
                  q.append([dr+r,dc+c])
                  fresh-=1
            time+=1
        if fresh == 0 : 
            return time 
        else: 
            return -1

                


        