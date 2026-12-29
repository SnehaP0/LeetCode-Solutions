class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1={}
        d2={}
        for i in s:
            if i in d1:
                d1[i]=d1[i]+1
            else:
                d1[i]=1
        for i in t:
            if i in d2:
                d2[i]=d2[i]+1
            else:
                d2[i]=1
        if len(s) != len(t):
            return False
        for i in d1:
            if i not in d2:
                return False
            else:
                if d1[i]!=d2[i]:
                    return False
                else:
                    continue
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna