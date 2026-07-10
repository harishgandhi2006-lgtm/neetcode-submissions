class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        left = 0
        right = left+1
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                result = max(result,profit)
                right +=1
            else:
                left = right
                right +=1
        return result
            