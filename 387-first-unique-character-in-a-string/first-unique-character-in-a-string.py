class Solution(object):
    def firstUniqChar(self, s):
        f=len(s)
        if f==1:
            return 0
        for i in range(len(s)-1):
            if s[i]==s[i+1]:
                continue
            elif s.count(s[i])==1:
                return i
        if s.count(s[f-1])==1:
            return (f-1)

        return -1
        
        """
        :type s: str
        :rtype: int
        """
        