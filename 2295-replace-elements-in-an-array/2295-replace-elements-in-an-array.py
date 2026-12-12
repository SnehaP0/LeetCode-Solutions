class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # for i in operations:
        #     if i[0] in nums:
        #         nums[nums.index(i[0])]=i[1]
        # return nums
        pos={}
        for i in range(len(nums)):
            pos[nums[i]]=i
        for i in operations:
            if i[0] in pos:
                idx=pos.pop(i[0])
                nums[idx]=i[1]
                pos[i[1]]=idx
        return nums

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna