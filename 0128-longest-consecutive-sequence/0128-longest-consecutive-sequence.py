class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # list1=[0]*(max(nums)+1)
        # list2=[0]
        # for i in nums:
        #     list1[i]=list1[i]+1
        # length=0
        # for i in range(len(list1)):
        #     if list1[i]==0:
        #         list2.append(length)
        #         length=0
        #     else:
        #         length=length+1
        # list2.append(length)
        # total=max(list2)
        # return total
        # this one works just within time
        nums=set(nums)
        best=0
        for x in nums:
            if x-1 not in nums:
                y=x+1
                while y in nums:
                    y=y+1
                best=max(best,y-x)
        return best

            
            
            

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna