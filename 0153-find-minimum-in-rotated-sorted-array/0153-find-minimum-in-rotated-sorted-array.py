class Solution:
    def findMin(self, nums: list[int]) -> int:
        if len(nums)==0:
            return -1
        high=len(nums)-1
        low=0
        while(low<high):
            mid=(low+high)//2
            if nums[mid]>nums[high]:
                low=mid+1
            else:
                high=mid
        pivot=low
        return nums[pivot]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna