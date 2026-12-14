class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        count={}
        for i in words:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        sorted_count=dict(sorted(count.items(),key=lambda item:item[1],reverse=True))
        count3={}
        for word, c in sorted_count.items():
            if c not in count3:
                count3[c] = []
            count3[c].append(word)
        list1=[]
        for c in count3:
            for word in sorted(count3[c]):
                if len(list1)==k:
                    break
                list1.append(word)
        return list1
        



        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna