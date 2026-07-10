class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
            
        p1 = 0
        p2 = len(height) - 1
        
        left_max = 0
        right_max = 0
        res = 0
        
        while p1 < p2:
            # Update the tallest wall seen from the left so far
            left_max = max(left_max, height[p1])
            # Update the tallest wall seen from the right so far
            right_max = max(right_max, height[p2])
            
            # Decide which side is the bottleneck (the shorter wall)
            if left_max < right_max:
                # Left side limits the water level. Calculate water at p1:
                res += left_max - height[p1]
                p1 += 1
            else:
                # Right side limits the water level. Calculate water at p2:
                res += right_max - height[p2]
                p2 -= 1
                
        return res