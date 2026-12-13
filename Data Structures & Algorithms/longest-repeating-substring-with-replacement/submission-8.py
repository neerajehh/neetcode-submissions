class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0 
        s_count = {}
        res = 0 
        for r in range(len(s)): 
            s_count[s[r]]= 1 + s_count.get(s[r],0)
            while (r-l+1 - max(s_count.values()) > k) : 
                s_count[s[l]] -=1
                l+=1
            res = max(res,r-l+1)
        return res 