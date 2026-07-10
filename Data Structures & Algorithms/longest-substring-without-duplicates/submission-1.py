class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        firstletter = 0
        count = 0
        for secondletter in range(len(s)):
            while s[secondletter] in char_set:
                char_set.remove(s[firstletter])
                firstletter +=1
            char_set.add(s[secondletter])
            count = max(count, secondletter-firstletter +1)
        return count
                