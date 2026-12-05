# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         n=len(prices)
#         i,j=0,n-1
#         profit_max=0
#         while i<j and i<n-1:
#             if prices[i]<prices[j]:
#                 profit=prices[j]-prices[i]
#                 profit_max=max(profit_max,profit)
#             j-=1
#             if i==j:
#                 i+=1
#                 j=n-1
#         return profit_max
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i in range(len(prices)-1, 0, -1):
            max_profit = max(max_profit, prices[i] - min(prices[0:i]))
        return max_profit