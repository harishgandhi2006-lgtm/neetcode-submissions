class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stacktemp, stackindex = stack.pop(-1)
                result[stackindex] = (i - stackindex)
            stack.append([t, i])

        return result

      
         

