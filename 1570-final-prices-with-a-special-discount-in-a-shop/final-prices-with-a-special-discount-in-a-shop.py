class Solution(object):
    def finalPrices(self, prices):
        st=[]
        res=prices[:]
        for i in range(len(prices)):
            while st and prices[st[-1]]>=prices[i]:
                res[st[-1]]=prices[st[-1]]-prices[i]
                st.pop()
            st.append(i)
        return res
        """
        :type prices: List[int]
        :rtype: List[int]
        """
        