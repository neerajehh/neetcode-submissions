class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}
        res = []
        for num in nums: 
            count_map[num] = 1 + count_map.get(num,0)
        freq = []
        for i in range(len(nums) + 1): 
            freq.append([])
        for num in count_map: 
            freq[count_map[num]].append(num )
        i = len(nums)  
        while i>0: 
            for num in freq[i]: 
                res.append(num)
            if len(res) == k : 
                break
            i-=1
        return res

        