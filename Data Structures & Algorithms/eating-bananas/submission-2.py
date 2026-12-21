class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        k = max(piles)
        while(l <= r):
            tk = (l + r)//2
            
            ht = 0
            for b in piles:
                ht += b//tk
                if b % tk != 0:
                    ht += 1
            
            print(f'k: {tk}, time: {ht}')
            if ht > h:
                l = tk + 1
            elif ht <= h:
                r = tk - 1
                k = tk
            
        return k

            

        