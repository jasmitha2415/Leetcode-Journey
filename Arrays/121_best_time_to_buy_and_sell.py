class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minp=float('inf')
        maxp=0
        for i in range(len(prices)):
            minp=min(prices[i],minp)
            maxp=max(maxp,prices[i]-minp)
        return maxp
        
        
