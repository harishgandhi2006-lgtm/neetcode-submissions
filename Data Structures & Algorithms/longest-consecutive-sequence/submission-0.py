class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        con = set(nums)
        count =0
        for i in nums:
            if i-1 not in con:
                length = 0
                while (length + i) in con:
                    length+=1
                count = max(length,count)
        return count
            