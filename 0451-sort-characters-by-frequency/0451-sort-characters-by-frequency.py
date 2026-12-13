class Solution:
    def frequencySort(self, s: str) -> str:
        count={}
        for i in s:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        k=""
        for i in sorted_count:
            k=k+(i*sorted_count[i])
        return k
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna