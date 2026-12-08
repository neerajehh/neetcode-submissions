class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i]
        heapq.heapify(stones)
        heapq.heapify(stones)
        while len(stones) > 1:  
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            if first == second: 
                continue 
            if second>first: 
                heapq.heappush(stones,-abs(second-first))
        if len(stones) == 0 : 
                return 0
        return -stones[0]
            


             

        