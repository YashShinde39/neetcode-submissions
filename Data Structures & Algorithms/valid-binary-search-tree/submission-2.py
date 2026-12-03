# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        lst=[]
        def dfs(node):
            if node is None:
                return
            dfs(node.left)
            lst.append(node.val)
            dfs(node.right)
        dfs(root)
        n=len(lst)

        max_lst=[0]*n
        max_val=float('-inf')
        for i in range(n):
            max_val=max(max_val,lst[i])
            max_lst[i]=max_val

        min_lst=[0]*n
        min_val=float('inf')
        for i in range(n-1,-1,-1):
            min_val=min(min_val,lst[i])
            min_lst[i]=min_val

        for i in range(n):
            if i-1>=0:
                if max_lst[i-1]>=lst[i]:
                    return False
            if i+1<=len(lst)-1:
                if min_lst[i+1]<=lst[i]:
                    return False
        return True