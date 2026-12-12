class Solution(object):
    def merge(self, intervals):
        l=[]
        i=0
        intervals.sort()
        l=[]
        i=0

        while i<len(intervals):
            if l and l[-1][1]>=intervals[i][0]:
                l[-1][1]=max(l[-1][1],intervals[i][1])
            else:
                l.append(intervals[i])
            i+=1
            
        return (l)
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        