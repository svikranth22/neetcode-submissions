class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        data = sorted(list(zip(position, speed)))
        times = []
        for pos, speed in data:
            t2 = (target - pos)/speed
            while times:
                #print(times)
                t1 = times[-1]
                if t1 > t2:
                    break
                times.pop()
            times.append(t2)
        return len(times)
        