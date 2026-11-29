class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visit = set()
        course_map = {}
        for num in range(numCourses): 
            course_map[num] = []
        for num,pre in prerequisites: 
            course_map[num].append(pre)
        def dfs(crs):
             if crs in visit: 
                return False 
             if course_map[crs] == []:
                 return True 
             visit.add(crs)
             for pre in course_map[crs]: 
                if not dfs(pre): 
                    return False 
             visit.remove(crs)
             course_map[crs] = []
             return True
        for crs in range(numCourses):
            if not dfs(crs): 
                return False 
        return True 
            
        