# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(curr,maxval): 
            if not curr:
                return 0 
            if curr.val>=maxval: 
                res = 1
            else:
                 res = 0 
            maxval = max(maxval,curr.val)
            res+=dfs(curr.left,maxval)
            res+=dfs(curr.right,maxval)
            return res
        return dfs(root,root.val)


        