# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if len(preorder)==0:
            return None
        root = TreeNode(preorder[0])
        ind=inorder.index(preorder[0])
        root.left=self.buildTree(preorder[1:ind+1],inorder[:ind])
        root.right=self.buildTree(preorder[ind+1:],inorder[ind+1:])
        return root

            




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna