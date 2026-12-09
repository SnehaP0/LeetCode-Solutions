class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        count={}
        left=0
        best=0
        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]]=count[nums[i]]+1
            else:
                count[nums[i]]=1
            while True:
                zeroes=count[0] if 0 in count else 0
                if zeroes<=k:
                    break
                lm=nums[left]
                count[lm] -=1
                if count[lm]==0:
                    del count[lm]
                left=left+1
            best=max(best,i-left+1)
        return best



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna