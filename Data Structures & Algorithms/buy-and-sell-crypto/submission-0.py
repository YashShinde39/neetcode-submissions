class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        lst=[0]*n
        max_price=0
        max_profit=0
        for i in range(n-1,-1,-1):
            max_price=max(prices[i],max_price)
            lst[i]=max_price
        
        for i in range(n):
            max_profit=max(max_profit,lst[i]-prices[i])
        
        return max_profit