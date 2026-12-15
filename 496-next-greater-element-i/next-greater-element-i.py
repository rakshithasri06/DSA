class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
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
        stack=[-1]
        res=[]
        for i in nums2:
            if stack and stack[-1]<i:
                stack.append(i)
        stack=stack[1:]
        for i in nums1:
            if i in stack and stack.index(i)!=len(stack)-1:
                res.append(stack[stack.index(i)+1])
            else:
                res.append(-1)
        return res
        '''
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        