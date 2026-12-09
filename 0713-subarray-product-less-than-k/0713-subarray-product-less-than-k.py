import math
class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        total=0
        count=[]
        left=0
        for i in range(len(nums)):
            count.append(nums[i])
            while count and math.prod(count)>=k:
                del count[0]
            total=total+len(count)
        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna