class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        HashMap = {}
        for i in nums:
            if i in HashMap:
                return True
            HashMap[i] = i
            i = i+1
        return False