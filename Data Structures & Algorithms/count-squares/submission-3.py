class CountSquares:

    def __init__(self):
        self.countMap = {}
        

    def add(self, point: List[int]) -> None:
        x = point[0]
        y = point[1]
        self.countMap[(x,y)] = 1 + self.countMap.get((x,y),0)
        

    def count(self, point: List[int]) -> int:
        res = 0 
        px = point[0]
        py = point[1]
        for x,y in self.countMap: 
            if (abs(px-x) != abs(py-y)) or x==px or y==py: 
                continue 
            if (x,py) in self.countMap and (px,y) in self.countMap: 
                res+= self.countMap[x,py] * self.countMap[px,y] * self.countMap[x,y]
        return res 

        
