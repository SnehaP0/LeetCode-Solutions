class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if len(nums)==0:
            return [-1,-1]
        list1=[]
        high1=len(nums)-1
        low1=0
        mid_found=-1
        while(low1<=high1):
            mid1=(low1+high1)//2
            if nums[mid1] == target:
                mid_found = mid1
                break
            elif(target<nums[mid1]):
                high1=mid1-1
            elif target>nums[mid1]:
                low1=mid1+1
        if mid_found==-1:
            list1.extend([-1,-1])
            return list1
        low2=0
        high2=mid_found
        while(low2<high2):
            mid2=(low2+high2)//2
            if target==nums[mid2]:
                high2=mid2
            else:
                low2=mid2+1
        first=low2
        low3=mid_found
        high3=len(nums)-1
        while(low3<high3):
            mid3=(low3+high3+1)//2
            if target==nums[mid3]:
                low3=mid3
            else:
                high3=mid3-1
        last=high3
        return [first,last]


        
                
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna