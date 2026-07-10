class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 1. Check if they are the same length
        if len(s) != len(t):
            return False

        HashMap1 = {}
        HashMap2 = {}

        # 2. Iterate through both strings simultaneously
        for i in range(len(s)):
            # Update count for string s
            char_s = s[i]
            HashMap1[char_s] = 1 + HashMap1.get(char_s, 0)
            
            # Update count for string t
            char_t = t[i]
            HashMap2[char_t] = 1 + HashMap2.get(char_t, 0)

        # 3. Compare the two HashMaps
        return HashMap1 == HashMap2