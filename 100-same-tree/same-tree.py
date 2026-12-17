# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        l=[]
        m=[]
        def traverse(root,arr):
            if root==None:
                arr.append(None)
                return 
            arr.append(root.val)
            traverse(root.left,arr)
            traverse(root.right,arr)
        traverse(p,l)
        traverse(q,m)
        return l==m
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        