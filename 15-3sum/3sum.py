class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        k=[]
        for i in range(len(nums)-2):
            l=i+1
            r=len(nums)-1
            while l<r:
                sums=nums[i]+nums[l]+nums[r]
                if sums==0 and [nums[i],nums[l],nums[r]]not in k:
                    k.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                else:
                    if sums>0:
                        r-=1
                    else:
                        l+=1
        return k


        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        