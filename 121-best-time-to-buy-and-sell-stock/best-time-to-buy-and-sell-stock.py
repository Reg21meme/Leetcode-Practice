class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        l = 0

        for r in range(len(prices)):
            if profit < (prices[r] - prices[l]):
                profit = prices[r] - prices[l]
            if prices[r] < prices[l]:
                l = r
            
        return profit