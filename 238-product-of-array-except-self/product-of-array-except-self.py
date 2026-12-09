class Solution(object):
    def productExceptSelf(self, nums):
        n=len(nums)
        r=[1]*n
        p=1
        s=1

        for i in range(n):
            r[i]=p
            p*=nums[i]
        
        for j in range(n-1,-1,-1):
            r[j]=r[j]*s
            s*=nums[j]
        
        return r


        """
        :type nums: List[int]
        :rtype: List[int]
        """
        