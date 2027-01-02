# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count=0
        path_max=[float('-inf')]
        def dfs(node):
            nonlocal count
            if not node:
                return
            if node.val>=path_max[-1]:
                count+=1
            path_max.append(max(path_max[-1],node.val))
            dfs(node.left)
            dfs(node.right)
            path_max.pop()
        
        dfs(root)
        return count