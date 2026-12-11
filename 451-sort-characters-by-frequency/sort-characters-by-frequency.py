class Solution(object):
    def frequencySort(self, s):
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        
        r=sorted(d,key=d.get,reverse=True)
        f=sorted(list(d))
        srt=''
        for i in r:
            srt+=i*d[i]
        return srt


        """
        :type s: str
        :rtype: str
        """
        