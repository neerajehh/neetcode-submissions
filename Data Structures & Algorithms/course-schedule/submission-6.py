class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        course_map = {}
        for i in range(numCourses):
             course_map[i] = []
        for crs,prereq in prerequisites:
             course_map[crs].append(prereq)
        visit = set()
        def dfs(crs):
            if crs in visit:
                 return False 
            if course_map[crs] ==[]:
                 return True 
            visit.add(crs)
            for pre in course_map[crs]:
                 if not dfs(pre):
                     return False
            visit.remove(crs)
            course_map[crs] = []
            return True 
        for i in range(numCourses) : 
            if not dfs(i): 
                return False 
        return True             

        