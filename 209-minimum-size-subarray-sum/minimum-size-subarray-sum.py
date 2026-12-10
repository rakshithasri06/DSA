class Solution(object):
    def minSubArrayLen(self, target, arr):
        left=0
        ml=float("inf")
        t=0
        for r in range(len(arr)):
            t=t+arr[r]
            while t>=target:
                l=r-left+1
                ml=min(ml,l)
                t-=arr[left]
                left+=1
        if ml==float("inf"):
            return 0
        
        return ml



        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        