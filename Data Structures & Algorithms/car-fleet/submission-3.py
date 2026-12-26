class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for p, s in zip(position, speed):
            cars.append([p, s])
        cars.sort(key = lambda x : x[0])
        res = 0
        curFleetTime = 0
        for i in range(len(cars)-1, -1, -1):
            p, s = cars[i]
            cur = (target - p) / s
            # this car is part of a new fleet
            if cur > curFleetTime:
                res += 1
                curFleetTime = cur
        
        return res
