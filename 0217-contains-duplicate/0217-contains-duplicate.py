class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        count={}
        for i in nums:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        for i in count:
            if count[i]==1:
                continue
            else:
                return True
        return False        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna