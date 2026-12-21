class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        oglen=len(arr)
        count={}
        for i in arr:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        op=0
        sorted_count=dict(sorted(count.items(),key=lambda item:item[1],reverse=True))
        full_list = []
        for num, c in sorted_count.items():
            full_list.extend([num] * c)
        j=len(full_list)
        for i in sorted_count:
            j=j-sorted_count[i]
            op=op+1
            if oglen//2>=j:
                return op

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna