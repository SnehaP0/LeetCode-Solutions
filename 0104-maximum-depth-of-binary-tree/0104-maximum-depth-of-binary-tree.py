class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(node, level, maxi):
            if node is None:
                return 0
            level = level + 1
            if node.left is None and node.right is None:
                if maxi < level:
                    maxi = level
                return maxi
            return max(dfs(node.left, level, maxi), dfs(node.right, level, maxi))
        return dfs(root, 0, 0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna