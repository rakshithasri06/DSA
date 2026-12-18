class Solution(object):
    def permuteUnique(self, nums):

        res = []
        a=set()
        def backtrack(curr):
            if len(curr) == len(nums) :
                if curr[:] not in res:
                    res.append(curr[:])
                return

            for i in range(len(nums)):
                if i not in a :
                    curr.append(nums[i])
                    a.add(i)
                    backtrack(curr)
                    curr.pop()
                    a.remove(i)

        backtrack([])
        return (res) 
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        