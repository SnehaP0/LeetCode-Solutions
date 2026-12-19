class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        n = len(s)
        total = Counter(s)
        def feasible(p):
            cnt = total.copy()
            for ch in target[:p]:
                if cnt[ch] == 0:
                    return False
                cnt[ch] -= 1
            return True
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        top = min(lo, n - 1)
        rem = total.copy()
        for ch in target[:top]:
            rem[ch] -= 1
        letters = sorted(total)
        for i in range(top, -1, -1):
            for c in letters:
                if c > target[i] and rem[c] > 0:
                    rem[c] -= 1
                    suffix = "".join(ch * rem[ch] for ch in letters)
                    return target[:i] + c + suffix
            if i > 0:
                rem[target[i - 1]] += 1
        return ""

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna