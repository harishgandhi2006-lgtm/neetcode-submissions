class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Guard clauses for short/empty strings
        if not s:
            return 0
        if len(s) == 1:
            return 1
            
        left = 0
        count = 0
        a = set()
        
        # 'right' acts as our explorer moving forward day by day
        for right in range(len(s)):
            
            # If the character at 'right' is a duplicate, 
            # remove characters from 'left' until the duplicate is gone
            while s[right] in a:
                a.remove(s[left])
                left += 1
                
            # Add the unique character to our set
            a.add(s[right])
            
            # Calculate the length using the window's boundary gap
            count = max(count, right - left + 1)
            
        return count