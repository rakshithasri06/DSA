class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        k=[]
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue   
            l=i+1
            r=len(nums)-1
            while l<r:
                sums=nums[i]+nums[l]+nums[r]
                q=[nums[i],nums[l],nums[r]]
                if sums==0:
                    k.append(q)
                    while l < r and nums[l] == nums[l+1]:
                        l += 1
                    while l < r and nums[r] == nums[r-1]:
                        r -= 1
                    l += 1
                    r -= 1
                elif sums>0:
                    r-=1
                else:
                    l+=1
        return k


        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        