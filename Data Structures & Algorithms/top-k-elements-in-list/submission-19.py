class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = {}
        res = []
        for x in nums: 
            nums_map[x] = 1 + nums_map.get(x,0)
        freq = []
        for i in range(len(nums) + 1 ): 
            freq.append([])
        for key in nums_map: 
            freq[nums_map[key]].append(key) 
        i = len(freq) - 1 
        while i>=0: 
            for num in freq[i]: 
             res.append(num)
            if len(res) == k : 
                break 
            i-=1
        return res 

        