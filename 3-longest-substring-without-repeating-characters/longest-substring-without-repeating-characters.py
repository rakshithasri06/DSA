class Solution(object):
    def lengthOfLongestSubstring(self, s):
        ml=0
        cd=set()
        left=0
        for r in range(len(s)):
            while s[r] in cd:
                cd.remove(s[left])
                left+=1
            cd.add(s[r])
            ml=max(ml,r-left+1)
        return ml



        """
        :type s: str
        :rtype: int
        """
        