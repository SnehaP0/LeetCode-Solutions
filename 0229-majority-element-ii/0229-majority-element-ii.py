class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]=d[i]+1
            else:
                d[i]=1
        list1=[]
        k=len(nums)//3
        for i in d:
            if d[i]>k:
                list1.append(i)
        return list1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna