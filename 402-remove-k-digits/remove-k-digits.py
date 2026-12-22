class Solution(object):
    def removeKdigits(self, num, k):
        st=[]
        for i in num:
            while st and int(i)<st[-1] and k>0:
                st.pop()
                k-=1
            st.append(int(i))

        while k>0 and st:
            st.pop()
            k-=1
            
        res=''.join(str(x) for x in st)
        res=res.lstrip('0')
        return res if res else "0"
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        