class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count={}
        left=0
        maxlen=0
        lens=0
        for right in range(len(s)):
            if s[right] in count:
                count[s[right]]=count[s[right]]+1
            else:
                count[s[right]]=1
            i=0
            values = list(count.values())
            while max(count.values()) > 1:
                count[s[left]]=count[s[left]]-1
                if count[s[left]]==0:
                    del count[s[left]]
                left=left+1
            lens=len(count)
            if maxlen<lens:
                maxlen=lens
        return maxlen




        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna