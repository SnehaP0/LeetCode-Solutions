class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        count={}
        left=0
        best=0
        for i in range(len(fruits)):
            ch=fruits[i]
            if ch in count:
                count[ch]=count[ch]+1
            else:
                count[ch]=1
            while(len(count)>2):
                count[fruits[left]] -=1
                if count[fruits[left]]==0:
                    del count[fruits[left]]
                left +=1
            best=max(best,i-left+1)
        return best



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna