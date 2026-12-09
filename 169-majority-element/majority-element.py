class Solution(object):
    def majorityElement(self, nums):
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        
        maxi=max(d.values())
        for i in d:
            if d[i]==maxi:
                return i
        

        """
        :type nums: List[int]
        :rtype: int
        """
        