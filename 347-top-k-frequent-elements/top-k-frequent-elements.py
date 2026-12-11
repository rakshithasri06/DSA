class Solution(object):
    def topKFrequent(self, nums, k):
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        r=sorted(d,key=d.get,reverse=True)
        return(r[:k])
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        