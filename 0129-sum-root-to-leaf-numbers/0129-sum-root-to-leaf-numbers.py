# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        d={}
        def makelist(r):
            if r is None:
                return
            else:
                d[r]=[]
                makelist(r.left)
                if r.left:
                    d[r].append(r.left)
                if r.right:
                    d[r].append(r.right)
                makelist(r.right)
            return d
        al=makelist(root)
        stack = [(root, None, [root.val])]   
        leaves = []
        while stack:
            node, parent, path = stack.pop()
            children = [x for x in al[node] if x != parent]
            if not children:
                leaves.append(path)
                continue
            for child in children:
                stack.append((child, node, path + [child.val]))
        list2 = []
        for path in leaves:
            val = 0
            for v in path:
                val = val * 10 + v
            list2.append(val)
        return sum(list2)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna