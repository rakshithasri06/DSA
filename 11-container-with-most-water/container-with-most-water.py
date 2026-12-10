class Solution(object):
    def maxArea(self, height):
        l=0
        r=len(height)-1
        maxi=0
        while l<r:
            cap=min(height[l],height[r])
            maxi=max(maxi,cap*(abs(l-r)))
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return (maxi)

        """
        :type prices: List[int]
        :rtype: int
        """
        
        """
        :type height: List[int]
        :rtype: int
        """
        