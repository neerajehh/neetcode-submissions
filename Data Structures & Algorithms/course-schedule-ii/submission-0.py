class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courses_map = {}
        for num in range(numCourses): 
            courses_map[num] = []
        for crs,prereq in prerequisites:
             courses_map[crs].append(prereq)
        cycle,seen = set(),set()
        res = []
        def dfs(crs): 
            if crs in cycle: 
                return False
            if crs in seen:
                 return True
            cycle.add(crs)
            for prereq in courses_map[crs]: 
                if not dfs(prereq) : 
                    return False
            cycle.remove(crs)
            seen.add(crs)
            res.append(crs)
            return True
        for i in range(numCourses): 
            if not dfs(i):
                 return []
        return res

        