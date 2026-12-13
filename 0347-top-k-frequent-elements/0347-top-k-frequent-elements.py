class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count={}
        for i in nums:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        list1=[]
        sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        for i in sorted_count:
            if k>0:
                list1.append(i)
            if k==0:
                break
            k=k-1
        return list1



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna