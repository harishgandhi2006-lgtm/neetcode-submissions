class Solution:
    def maxArea(self, heights: List[int]) -> int:
        pointer1 = 0
        pointer2 = len(heights) - 1
        value = 0
        
        while pointer1 < pointer2:
            # Fix 1: Width is the distance BETWEEN pointers (subtraction)
            currentamount = (pointer2 - pointer1) * min(heights[pointer1], heights[pointer2])
            value = max(currentamount, value)
            
            # Fix 2: Clean if/else movement to step inward from both sides
            if heights[pointer1] < heights[pointer2]:
                pointer1 += 1
            else:
                pointer2 -= 1  # Decrement pointer2 to move leftward

        return value