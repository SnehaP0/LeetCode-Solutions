class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        high=len(arr)-1
        low=0
        while low<high:
            mid=(high+low)//2
            if arr[mid]<arr[mid+1]:
                low=mid+1
            else:
                high=mid
        return low

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna