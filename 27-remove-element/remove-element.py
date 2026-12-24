class Solution(object):
    def removeElement(self, nums, val):
        l = 0
        r = 0

        while r < len(nums):
            if nums[r] != val:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
            r += 1

        return l