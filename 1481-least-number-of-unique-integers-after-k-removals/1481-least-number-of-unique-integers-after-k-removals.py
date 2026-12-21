class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        count={}
        for i in arr:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        sorted_count=dict(sorted(count.items(),key=lambda item:item[1]))
        full_list = []
        for num, c in sorted_count.items():
            full_list.extend([num] * c)
        while k!=0:
            del full_list[0]
            k=k-1
        if len(full_list)==0:
            return 0
        unique = list(dict.fromkeys(full_list))
        return len(unique)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna