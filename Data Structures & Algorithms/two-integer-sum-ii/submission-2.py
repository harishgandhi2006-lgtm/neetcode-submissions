class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0
        last = len(numbers) - 1
        res = []
        
        while first < last:
            if numbers[first] + numbers[last] < target:
                first += 1
            if numbers[first] + numbers[last] > target:
                last -= 1
            if numbers[first] + numbers[last] == target:
                res.append(first+1)
                res.append(last+1)
                break
        return res