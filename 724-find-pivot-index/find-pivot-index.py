class Solution(object):
    def pivotIndex(self, nums):
        ts=sum(nums)
        ls=0
        for i in range(len(nums)):
            rs=ts-ls-nums[i]
            if ls==rs:
                return i
            ls+=nums[i]
        return -1

        
        

        """
        :type nums: List[int]
        :rtype: int
        """
        