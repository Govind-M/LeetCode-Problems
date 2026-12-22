class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxProfit = 0
        currProfit = 0
        minPrice = float("inf")

        for i in range(len(prices)):
            minPrice = min(minPrice, prices[i])
            currProfit = prices[i] - minPrice
            maxProfit = max(maxProfit, currProfit)

        return maxProfit