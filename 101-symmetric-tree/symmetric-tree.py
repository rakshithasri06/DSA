# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        def invertTree(root):
            if root==None:
                return 
            root.left, root.right = root.right, root.left
            invertTree(root.left)
            invertTree(root.right)
        invertTree(root.left)
        l=[]
        m=[]
        def traverse(root,arr):
            if root==None:
                arr.append(None)
                return 
            arr.append(root.val)
            traverse(root.left,arr)
            traverse(root.right,arr)
        traverse(root.left,l)
        traverse(root.right,m)
        
        return l==m


        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        