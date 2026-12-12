class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        for i in range(n): 
            adj[i] = []
        for n1,n2 in edges: 
            adj[n1].append(n2)
            adj[n2].append(n1)
        visit = set()
        def dfs(n1): 
            if n1 in visit: 
                return 
            visit.add(n1)
            for n in adj[n1]:
                 dfs(n)
        count = 0 
        for i in range(n): 
            if i not in visit:
                 count+=1
                 dfs(i)
        return count
            

        
        