class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        for i in range(n): 
            adj[i] = []
        for num,nei in edges:
             adj[num].append(nei)
             adj[nei].append(num)
        visit = set()
        def dfs(node):
            if node in visit: 
                return False 
            visit.add(node)
            for nei in adj[node]: 
                dfs(nei)
        count = 0
        for i in range(n): 
            if i not in visit: 
                count+=1
                dfs(i)
        return count