class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        res=False
        n=len(s1)
        need={}
        for ch in s1:
            if ch in need:
                need[ch]=need[ch]+1
            else:
                need[ch]=1
        have={}
        for i in range(len(s2)):
            if s2[i] in have:
                have[s2[i]]=have[s2[i]]+1
            else:
                have[s2[i]]=1
            if i>=n:
                old=s2[i-n]
                have[old]=have[old]-1
                if have[old]==0:
                    del have[old]
            if have==need:
                return True
        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna