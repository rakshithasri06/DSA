
class Solution(object):
    def sumSubarrayMins(self, arr):
        n=len(arr)

        st=[]
        right={}

        # Next smaller distance
        for i in range(n):
            while st and arr[st[-1]] > arr[i]:
                x=st.pop()
                right[x]=i-x

            st.append(i)

        for i in st:
            right[i]=n-i

        st=[]
        left={}

        # Previous smaller distance
        for i in range(n-1,-1,-1):
            while st and arr[st[-1]] >= arr[i]:
                x=st.pop()
                left[x]=x-i

            st.append(i)

        for i in st:
            left[i]=i+1

        # Calculate contribution
        ans=0

        for i in range(n):
            ans += arr[i]*left[i]*right[i]

        return ans % (10**9+7)
