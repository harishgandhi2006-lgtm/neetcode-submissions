class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        
        l = 0
        for r in range(len(s)):
            # Update the frequency tally for the incoming character
            count[s[r]] = 1 + count.get(s[r], 0)
            
            # If the number of replacements needed exceeds our budget 'k',
            # shrink the window from the left and evict characters from our tally
            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1
                
            # Keep track of the maximum valid window size seen so far
            res = max(res, r - l + 1)
            
        return res