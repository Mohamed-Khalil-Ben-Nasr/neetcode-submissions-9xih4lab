class TimeMap:

    def __init__(self):
        self.keys = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keys[key].append([timestamp, value])
        return  

    def get(self, key: str, timestamp: int) -> str:
        if (len(self.keys[key]) == 0 or self.keys[key][0][0] > timestamp):
            return ""
        
        l, r = 0, len(self.keys[key])-1
        res = ""
        while l <= r:
            mid = (l+r) // 2
            prevT = self.keys[key][mid][0]
            if prevT > timestamp:
                r = mid - 1
            else:
                # keep looking for the largest timestamp_prev
                res = self.keys[key][mid][1]
                l = mid + 1
        
        return res 
        
