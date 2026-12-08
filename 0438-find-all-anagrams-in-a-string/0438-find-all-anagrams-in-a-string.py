class Solution(object):
    def findAnagrams(self, s, p):
        res = []
        n = len(p)
        need = {}
        for ch in p:
            need[ch] = need.get(ch, 0) + 1

        have = {}
        for i in range(len(s)):
            have[s[i]] = have.get(s[i], 0) + 1       # add new letter

            if i >= n:                                # remove old letter
                old = s[i - n]
                have[old] -= 1
                if have[old] == 0:
                    del have[old]

            if have == need:
                res.append(i - n + 1)

        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna