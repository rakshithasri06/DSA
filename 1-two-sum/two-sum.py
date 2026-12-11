class Solution(object):
    def twoSum(self, nums, target):

        d={}
        for i in range(len(nums)):
            c=target-nums[i]
            if c in d:
                return (d[c],i)
            d[nums[i]]=i


        '''
        l=[]
        for i in range(len(nums)):
            n=nums[:i]+nums[i+1:]
            if (target-nums[i] ) in n:
                l.append(i)
        return l
        '''
        
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        