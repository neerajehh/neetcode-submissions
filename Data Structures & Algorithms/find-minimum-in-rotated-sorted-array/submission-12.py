class Solution:
    def findMin(self, nums: List[int]) -> int:
        num_min = float("infinity")
        for num in nums:
         if num<num_min:
             num_min = num 
        return num_min 
        