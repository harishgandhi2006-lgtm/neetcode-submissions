class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        PrevMaps = {}
        for i, n in enumerate(nums):
            difference = target - n
            if difference in PrevMaps:
                return[PrevMaps[difference], i]
            PrevMaps[n] = i

