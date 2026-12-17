import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        time = r
        while l <= r:
            m = math.ceil((l + r)/2)
            calculate = 0
            
            for i in piles:
                calculate += math.ceil(i / m)
            if calculate <= h:
                time = min(time,m)
                r = m - 1
            elif calculate > h:
                l = m + 1
        return time
            
    
    