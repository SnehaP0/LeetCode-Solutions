class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        n=len(s)
        total=Counter(s)
        def feasible(p):
            cnt=total.copy()
            for i in target[:p]:
                if cnt[i]==0:
                    return False
                cnt[i]=cnt[i]-1
            return True
        lo=0
        hi=n
        while lo<hi:
            mid=(lo+hi+1)//2
            if feasible(mid):
                lo=mid
            else:
                hi=mid-1
        top=min(lo,n-1)
        rem=total.copy()
        for i in target[:top]:
            rem[i]=rem[i]-1
        letter=sorted(total)
        for i in range(top,-1,-1):
            for c in letter:
                if c>target[i] and rem[c]>0:
                    rem[c]=rem[c]-1
                    suffix="".join(ch*rem[ch] for ch in letter)
                    return target[:i]+c+suffix
            if i>0:
                rem[target[i-1]] +=1
        return ""

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna