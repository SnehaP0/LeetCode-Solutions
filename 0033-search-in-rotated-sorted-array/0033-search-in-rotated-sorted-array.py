class Solution:
    def search(self, nums: list[int], target: int) -> int:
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
        low2=0
        high2=len(nums)-1
        if nums[pivot]<=target<=nums[high2]:
            lo=pivot
            hi=len(nums)-1
        else:
            lo=0
            hi=pivot-1
        while lo<=hi:
            mi=(lo+hi)//2
            if target> nums[mi]:
                lo=mi+1
            elif target<nums[mi]:
                hi=mi-1
            else:
                return mi
        return -1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna