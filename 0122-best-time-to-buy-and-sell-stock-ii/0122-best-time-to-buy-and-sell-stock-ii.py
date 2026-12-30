class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        n=len(prices)
        for i in range(1,n):
            if prices[i]>prices[i-1]:
                profit=profit+prices[i]-prices[i-1]
        return profit
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna