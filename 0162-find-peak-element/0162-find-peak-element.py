class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        if len(nums)<2:
            return 0
        high=len(nums)-1
        low=0
        while(low<high):
            mid=(high+low)//2
            if nums[mid]>nums[mid+1] and nums[mid]>nums[mid-1]:
                return mid
            elif nums[mid]<nums[mid+1]:
                low=mid+1
            else:
                high=mid
        return low

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna