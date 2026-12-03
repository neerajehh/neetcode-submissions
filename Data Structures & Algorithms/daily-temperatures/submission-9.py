class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures)): 
            today_temp = temperatures[i]
            while stack:
                top_index = stack[-1]
                top_temp = temperatures[top_index]
                if today_temp>top_temp: 
                    res[top_index] = i - top_index
                    stack.pop()
                else:
                     break
            stack.append(i)
        return res


        