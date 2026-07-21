class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 0
        maxProfit = 0
        # 10 5 3 1 8
        # price[buy] < price[sell]
        for r in range(len(prices)):
            if prices[l] <= prices[r]:
                # compute profit:
                currProfit = prices[r] - prices[l]
            else:
                # found a lower price could buy:
                l = r
            maxProfit = max(maxProfit, currProfit)
        return maxProfit

                