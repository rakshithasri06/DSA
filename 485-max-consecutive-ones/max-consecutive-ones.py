class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        i=0
        ml=0
        c=0
        for j in range(len(nums)):
            if nums[j]==1:
                c+=1
            else:
                ml=max(ml,c)
                c=0
                i=j+1
        ml=max(ml,c)
        return(ml)
        """
        :type nums: List[int]
        :rtype: int
        """
        