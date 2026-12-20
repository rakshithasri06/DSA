class Solution(object):
    def subArrayRanges(self, nums):
        sums = 0

        for i in range(len(nums)):
            mini = nums[i]
            maxi = nums[i]

            for j in range(i, len(nums)):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])

                sums += maxi - mini

        return sums

        """
        :type nums: List[int]
        :rtype: int
        """
        