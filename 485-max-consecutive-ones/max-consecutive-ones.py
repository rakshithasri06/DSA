class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        i=0
        ml=0
        c=0
        for j in nums:
            if j==1:
                c+=1
                ml=max(ml,c)
            else:
                c=0

        return(ml)
        """
        :type nums: List[int]
        :rtype: int
        """
        