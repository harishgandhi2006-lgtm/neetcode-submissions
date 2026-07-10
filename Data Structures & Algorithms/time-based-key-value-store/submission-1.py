class TimeMap:

    def __init__(self):
        self.store = {}        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([timestamp, value])


    def get(self, key: str, timestamp: int) -> str:
        # 1. Grab the timeline list for this key. If the key doesn't exist, default to an empty list.
        values = self.store.get(key, [])
        if not values:
            return ""
        left = 0
        right = len(values)-1
        res =""
        while left <= right:
            mid = (left + right) //2
            if values[mid][0] <= timestamp:
                res = values[mid][1]
                left = mid +1
            else: 
                right = mid-1
        return res
