class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        list1=[]
        d={}
        for i in range(len(nums)):
            c=nums[i]
            d[c]=i
        for i in range(len(nums)):
            x=nums[i]
            if target-x in d and d[target-x]!=i:
                list1.append(i)
                list1.append(d[target-x])
                return list1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna