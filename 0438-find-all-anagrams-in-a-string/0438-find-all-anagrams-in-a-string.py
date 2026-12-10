class Solution(object):
    def findAnagrams(self, s, p):
        list1=[]
        count={}
        left=0
        for i in range(len(p)):
            if p[i] in count:
                count[p[i]]=count[p[i]]+1
            else:
                count[p[i]]=1
        have={}
        for i in range(len(s)):
            if s[i] in have:
                have[s[i]]=have[s[i]]+1
            else:
                have[s[i]]=1
            if i>=len(p):
                old=s[i-len(p)]
                have[old]-=1
                if have[old]==0:
                    del have[old]
            if have==count:
                    list1.append(i-len(p)+1)
        return list1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna