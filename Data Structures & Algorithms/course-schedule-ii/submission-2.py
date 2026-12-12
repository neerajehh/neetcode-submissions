class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        num_courses = {}
        for i in range(numCourses): 
            num_courses[i] = []
        for crs,pre in prerequisites: 
            num_courses[crs].append(pre)
        res = []
        cycle,visit = set(),set()
        def dfs(crs) : 
            if crs in cycle: 
                return False 
            if crs in visit:
                return True 
            cycle.add(crs)
            for pre in num_courses[crs]:
                if not dfs(pre): 
                    return False 
            cycle.remove(crs)
            visit.add(crs)
            res.append(crs)
            return True 
        for i in range(numCourses):
             if not dfs(i):
                return []
        return res
            
