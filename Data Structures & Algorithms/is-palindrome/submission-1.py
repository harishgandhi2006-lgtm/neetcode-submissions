class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = 0
        m = len(s)-1
        
        while n < m:
            if not s[n].isalnum():
                n+=1
                continue 
            if not s[m].isalnum():
                m-=1 
                continue
            if s[n].lower() != s[m].lower():
                return False

            n+=1
            m-=1
        return True
            

            
