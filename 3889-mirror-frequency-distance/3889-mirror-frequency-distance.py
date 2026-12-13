class Solution:
    def mirrorFrequency(self, s: str) -> int:
        d={'a':'z','b':'y','c':'x','d':'w','e':'v','f':'u','g':'t','h':'s',
           'i':'r','j':'q','k':'p','l':'o','m':'n',
           '0':'9','1':'8','2':'7','3':'6','4':'5'}
        for key, val in list(d.items()):
            d[val] = key
        count={}
        for i in s:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        total = 0
        for c in d:
            m = d[c]
            if c < m:
                total += abs(count.get(c, 0) - count.get(m, 0))
        return total
                    

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna