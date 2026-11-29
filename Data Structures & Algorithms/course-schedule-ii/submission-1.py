class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        course_map = {}
        for i in range(numCourses): 
            course_map[i] = []
        for crs , prereq in prerequisites: 
            course_map[crs].append(prereq)
        res = []
        seen , cycle = set(),set()
        def dfs(crs): 
            if crs in cycle: return False 
            if crs in seen: 
                return True 
            cycle.add(crs)
            for prereq in course_map[crs]: 
                if not dfs(prereq):
                     return False 
            cycle.remove(crs)
            seen.add(crs)
            res.append(crs)
            return True
        for i in range(numCourses): 
            if not dfs(i): 
                return []
        return res


        