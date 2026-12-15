class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        '''
        res=[]
        for i in nums1:
            for j in nums2[nums2.index(i):]:
                if j>i:
                    res.append(j)
                    break
                if j==nums2[-1]:
                    res.append(-1)
        return res
        '''
        stack=[]
        res=[]
        d={}

        for i in nums2:
            while stack and stack[-1]<i:
                d[stack[-1]]=i
                stack.pop()
            stack.append(i)

        for j in nums1:
            if j in d:
                res.append(d[j])
            else:
                res.append(-1)

        return (res)

                

        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        