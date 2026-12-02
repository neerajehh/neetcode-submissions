class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        numMax = 1 
        numMin = 1 
        res = max(nums)
        for n in nums:
            if nums == 0 :
                numMax = 1 
                numMin = 1 
            temp = numMax 
            numMax = max(n*numMax,n*numMin,n)
            numMin = min(n*temp,n*numMin,n)
            res = max(res,numMax)
        return res 




             
        