class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_map = {}
        for x in s1: 
            s1_map[x] = 1 + s1_map.get(x,0)
        l = 0 
        s2_map = {}
        for r in range(len(s2)): 
            s2_map[s2[r]] = 1 + s2_map.get(s2[r],0)
            while r-l+1 > len(s1): 
                s2_map[s2[l]] -=1
                if  s2_map[s2[l]] == 0 :
                    del s2_map[s2[l]]
                l+=1
            if s2_map == s1_map: 
                return True
        return False 
        