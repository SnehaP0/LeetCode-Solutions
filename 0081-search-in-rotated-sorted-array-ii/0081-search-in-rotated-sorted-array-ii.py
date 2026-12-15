class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        if len(nums)==0:
            return False
        if target in nums:
            return True
        else:
            return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna