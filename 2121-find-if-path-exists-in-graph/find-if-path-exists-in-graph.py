class Solution(object):
    def validPath(self, n, edges, source, destination):
        if len(edges)==0:
            if source==destination:
                return True
                
            return False
        d = {}
        for i,j in edges:
            if i not in d:
                d[i] = []
            if j not in d:
                d[j] = []
            d[i].append(j)
            d[j].append(i)
        a=set()
        a.add(source)
        def dfs(i):
            if i==destination:
                return True
            for j in (d[i]):
                if j not in a:
                    a.add(j)
                    if dfs(j):
                        return True
            return False
        return(dfs(source))
    
    
    
    
    
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        