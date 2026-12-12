class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(n):
            reversed_n = int(str(nums[i])[::-1])
            nums.append(reversed_n)
        count={}
        for i in nums:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        return len(count)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna