class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        count = {0: 1}           # prefix sum 0 has appeared once (the empty prefix)
        psum = 0                 # running prefix sum
        total = 0

        for x in nums:
            psum += x                                  # add current number to the prefix sum
            if psum - goal in count:                   # earlier prefixes that give a subarray sum of goal
                total += count[psum - goal]
            if psum in count:                          # record the current prefix sum
                count[psum] += 1
            else:
                count[psum] = 1

        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna