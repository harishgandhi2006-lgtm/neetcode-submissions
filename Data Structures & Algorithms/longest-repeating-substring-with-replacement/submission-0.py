class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        totalcount=0
        firstletter = 0
        secondletter = firstletter +1
        for secondletter in range(len(s)):
            count[s[secondletter]] = 1+ count.get(s[secondletter],0)
            while secondletter - firstletter +1 - max(count.values()) >k:
                count[s[firstletter]] -=1
                firstletter +=1
            totalcount = max(totalcount, secondletter - firstletter +1)
        return totalcount