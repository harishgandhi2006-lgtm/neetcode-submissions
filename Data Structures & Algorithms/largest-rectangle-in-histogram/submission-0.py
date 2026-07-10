class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # Stores tuples of: (start_index, height)
        max_area = 0
        
        for i, h in enumerate(heights):
            # 'start' tracks how far left this current bar 'h' can extend
            start = i 
            
            # Trigger: pop if the stack top height is strictly greater than current 'h'
            while stack and stack[-1][1] > h:
                popped_index, popped_height = stack.pop()
                
                # Calculate width using our current timeline marker 'i'
                width = i - popped_index
                max_area = max(max_area, popped_height * width)
                
                # Update our current bar's starting position to match the popped bar
                start = popped_index
                
            # Permanently package our finalized start boundary and height together
            stack.append((start, h))
            
        # Cleanup loop: Process any remaining bars that never hit a shorter right boundary
        while stack:
            popped_index, popped_height = stack.pop()
            # These survivors safely extended all the way to the end of the histogram
            width = len(heights) - popped_index
            max_area = max(max_area, popped_height * width)
            
        return max_area