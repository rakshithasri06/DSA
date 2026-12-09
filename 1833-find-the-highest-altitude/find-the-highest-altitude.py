class Solution(object):
    def largestAltitude(self, gain):
        res=[0]*(len(gain)+1)
        for i in range(len(gain)):
            res[i+1]=res[i]+gain[i]
        return (max(res))
        """
        :type gain: List[int]
        :rtype: int
        """
        