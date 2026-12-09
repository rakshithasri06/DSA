class Solution(object):
    def maxProfit(self, prices):
        prof=0
        mini=prices[0]
        for i in range(1,len(prices)):
            prof=max(prof,prices[i]-mini)
            mini=min(mini,prices[i])
        return prof

        """
        :type prices: List[int]
        :rtype: int
        """
        