class Solution(object):
    def twoSum(self, nums, target):
        l=[]
        for i in range(len(nums)):
            n=nums[:i]+nums[i+1:]
            if (target-nums[i] ) in n:
                l.append(i)
        return l
        
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        