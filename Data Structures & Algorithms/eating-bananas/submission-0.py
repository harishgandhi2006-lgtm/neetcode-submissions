class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lower = 1
        upper = max(piles)
        x = 0
        y = len(piles)
        k = float('inf')
        
        while lower <= upper:
            total = 0
            total_hours = (lower+ upper) //2
            for i in range(len(piles)):
                total += math.ceil(piles[i]/total_hours)
            if total > h:
                lower = total_hours + 1
            elif total <= h:
                k = min(k,total_hours)
                upper = total_hours - 1
        return k

            