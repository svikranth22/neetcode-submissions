class TimeMap:

    def __init__(self):
        self.tmap = defaultdict(dict)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.tmap[key][timestamp] = value
        

    def get(self, key: str, timestamp: int) -> str:
        tsmap = self.tmap.get(key, None)
        if not tsmap:
            return ""

        val = tsmap.get(timestamp, None)
        if val:
            return val
        
        timestamps = list(tsmap.keys())

        print(tsmap)
        print(timestamps)

        l, r = 0, len(timestamps) - 1
        t = -1
        while (l <= r):
            m = (l + r)//2
            print('b', l, m, r)
            if timestamp > timestamps[m]:
                t = max(t, timestamps[m])
                l = m + 1
            else:
                r = m - 1
        
        return tsmap.get(t, "")