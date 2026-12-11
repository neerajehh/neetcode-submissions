class CountSquares:

    def __init__(self):
        self.pts = {}
        

    def add(self, point: List[int]) -> None:
        x = point[0]
        y = point[1]
        self.pts[(x,y)] = 1 + self.pts.get((x,y),0)
      
        

    def count(self, point: List[int]) -> int:
        px = point[0]
        py = point[1]
        res = 0 
        for x,y in self.pts: 
            if abs(px-x) != abs(py-y) or px==x or py==y: 
                continue
            if (x,py) in self.pts and (px,y) in self.pts: 
                res += self.pts[(x,py)] * self.pts[(px,y)] * self.pts[(x,y)]
        return res 
        
