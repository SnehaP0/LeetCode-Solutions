# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections
class Solution:
    def kthLargestLevelSum(self, root: TreeNode | None, k: int) -> int:
        if root is None:
            return 0
        d={}
        def makelist(r):
            if r is None:
                return 
            else:
                d[r.val]=[]
                makelist(r.left)
                if r.left:
                    d[r.val].append(r.left.val)
                if r.right:
                    d[r.val].append(r.right.val)
                makelist(r.right)
            return d
        makelist(root)
        queue=collections.deque([root])
        visited=[]
        while queue:
            lvl=[]
            for _ in range(len(queue)):
                node=queue.popleft()
                lvl.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            visited.append(lvl)
        list2=[]
        for i in visited:
            s=sum(i)
            list2.append(s)
        list2.sort(reverse=True)
        if k<=len(list2):
            return list2[k-1]
        else:
            return -1


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna