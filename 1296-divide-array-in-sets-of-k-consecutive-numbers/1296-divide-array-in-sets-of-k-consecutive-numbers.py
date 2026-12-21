class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        nums.sort()
        if len(nums)%k !=0:
            return False
        while nums:
            first = nums[0]
            for x in range(first, first + k):
                if x not in nums:
                    return False
                nums.remove(x)
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna