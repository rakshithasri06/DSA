class Solution(object):
    def twoSum(self, n, target):
        l=0
        r=len(n)-1
        while l<r:
            t = n[l]+n[r]
            if t==target:
                return [l+1,r+1]
            elif t>target:
                r-=1
            else:
                l+=1
            
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        