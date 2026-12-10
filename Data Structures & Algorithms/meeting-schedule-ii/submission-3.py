"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = []
        for i in intervals:
            start.append(i.start)
        end = []
        for i in intervals:
             end.append(i.end)
        start.sort()
        end.sort()
        res = 0 
        cnt = 0 
        s = 0 
        e = 0 
        while s<len(start): 
            if start[s]<end[e]: 
                cnt+=1
                s+=1
            else: 
                cnt-=1
                e+=1
            res = max(cnt,res)
        return res

        