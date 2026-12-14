class Solution:
    def minMirrorPairDistance(self, nums):
        last_index = {}
        best = float('inf')
        j = 0
        for x in nums:
            if x in last_index:
                best = min(best, j - last_index[x])
            last_index[int(str(x)[::-1])] = j
            j += 1
        return best if best != float('inf') else -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna