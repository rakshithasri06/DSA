class Solution(object):
    def permute(self, nums):
        g=[]
        def per(curr):
            if len(curr)==len(nums):
                g.append(curr[:])
                return 
            for i in range(len(nums)):
                if nums[i] not in curr:
                    curr.append(nums[i])                
                    per(curr)
                    curr.pop()
        per([])
        return g

        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        