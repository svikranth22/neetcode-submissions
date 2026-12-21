class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        k = max(piles)
        while(l <= r):
            tk = (l + r)//2
            
            ht = 0
            for b in piles:
                ht += math.ceil(b/tk)
    
            if ht > h:
                l = tk + 1
            elif ht <= h:
                r = tk - 1
                k = tk
            
        return k

            

        