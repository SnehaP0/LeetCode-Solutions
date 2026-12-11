class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        maxlen=0
        substrings=[]
        z = "" 
        for start in range(len(s)):
            for end in range(start+1,len(s)+1):
                substrings.append(s[start:end])
        for j in substrings:
            letters = set(j)
            flag = True
            for c in letters:
                if c.swapcase() not in letters:
                    flag = False
                    break
            if flag and maxlen < len(j):
                maxlen = len(j)
                z = j
        
        return z
            

            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna