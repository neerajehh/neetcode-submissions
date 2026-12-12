class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        time = 0 
        fresh = 0 
        def rotten(r,c):
             nonlocal fresh
             if r not in range(ROWS) or c not in range(COLS) or grid[r][c] !=1: 
                return 
             grid[r][c] = 2 
             q.append([r,c])
             fresh-=1

        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 2 : 
                    q.append([r,c])
                if grid[r][c] == 1: 
                    fresh+=1
    
        while q and fresh>0: 
         for i in range(len(q)):
          r,c = q.popleft()
          rotten(r+1,c)
          rotten(r-1,c)
          rotten(r,c+1)
          rotten(r,c-1)
         time+=1
        if fresh == 0 : 
            return time 
        return -1
        


         
        