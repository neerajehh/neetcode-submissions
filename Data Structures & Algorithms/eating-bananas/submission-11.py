class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
       l = 1 
       r = max(piles) 
       res = max(piles)
       while l<=r: 
         k = (l+r) // 2 
         time = 0 
         for p in piles: 
            time+=math.ceil(p/k)
         if time<=h: 
            r = k - 1 
            res = min(k,res)
         else: 
            l = k+1
       return res

