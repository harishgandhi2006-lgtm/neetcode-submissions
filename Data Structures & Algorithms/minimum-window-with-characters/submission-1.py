class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""
        
        count, window = {}, {}
        res = [-1, -1]
        resLen = float("infinity")
        left = 0
        
        for c in t:
            count[c] = 1 + count.get(c, 0)
            
        have, need = 0, len(count)
        
        for right in range(len(s)):
            c = s[right]
            # FIX HERE: Read from 'window' to properly accumulate counts!
            window[c] = 1 + window.get(c, 0) 
            
            if c in count and window[c] == count[c]:
                have += 1
                
            while have == need:
                if (right - left + 1) < resLen:
                    res = [left, right]
                    resLen = (right - left + 1)
                    
                if s[left] in count and window[s[left]] == count[s[left]]:
                    have -= 1
                    
                window[s[left]] -= 1
                left += 1
                
        left, right = res
        return s[left:right+1] if resLen != float("infinity") else ""