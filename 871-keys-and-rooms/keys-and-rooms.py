class Solution(object):
    def canVisitAllRooms(self, rooms):
        d={}
        k=0
        for i in range(len(rooms)):
            d[i]=rooms[i]
            if rooms[i]==[]:
                k+=1
        a=set()
        a.add(0)
        def dfs(i):
            for j in d[i]:
                if j not in a:
                    a.add(j)

                    dfs(j)
        dfs(0)
        if len(a)==len(rooms):
            return True
        else:
            return False
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        