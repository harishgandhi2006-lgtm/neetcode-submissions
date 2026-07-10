class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        totalCount = 0
        firstletter = 0
        for secondletter in range(len(s)):
            while s[secondletter] in char_set:
                char_set.remove(s[firstletter])
                firstletter +=1
            char_set.add(s[secondletter])
            totalCount = max(totalCount, secondletter-firstletter +1)
        return totalCount


