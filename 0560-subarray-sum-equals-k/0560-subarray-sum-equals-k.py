class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # total=0
        # substrings=[]
        # for start in range(len(nums)):
        #     for end in range(start+1,len(nums)+1):
        #         if sum(nums[start:end])==k:
        #             total=total+1
        # return total
        # again not wrong time limit exceeded
        
        prefix=0
        answer=0
        count={0:1}
        for i in nums:
            prefix=prefix+i
            if prefix-k in count:
                answer=answer+count[prefix-k]
            if prefix in count:
                count[prefix]=count[prefix]+1
            else:
                count[prefix]=1
        return answer

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna