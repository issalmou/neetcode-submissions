class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        i,j=0,n-1
        profit_max=0
        while i<j and i<n-1:
            if prices[i]<prices[j]:
                profit=prices[j]-prices[i]
                profit_max=max(profit_max,profit)
            j-=1
            if i==j:
                i+=1
                j=n-1
        return profit_max
