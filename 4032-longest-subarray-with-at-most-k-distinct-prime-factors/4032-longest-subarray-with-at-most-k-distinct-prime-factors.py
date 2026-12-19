class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        M = max(nums)
        spf = list(range(M + 1))
        for i in range(2, int(M ** 0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, M + 1, i):
                    if spf[j] == j:
                        spf[j] = i
        def primes(x):
            s = set()
            while x > 1:
                p = spf[x]
                s.add(p)
                while x % p == 0:
                    x //= p
            return s
        prime_sets = [primes(x) for x in nums]
        def valid_window(L):
            count = {}
            distinct = 0
            for i in range(n):
                for p in prime_sets[i]:
                    if p in count:
                        current = count[p]
                    else:
                        current = 0
                    if current == 0:
                        distinct += 1
                    if p in count:
                        count[p] = count[p] + 1
                    else:
                        count[p] = 1
                if i >= L:
                    for p in prime_sets[i - L]:
                        count[p] -= 1
                        if count[p] == 0:
                            distinct -= 1
                if i >= L - 1 and distinct <= k:
                    return True
            return False

        lo, hi, best = 1, n, 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if valid_window(mid):
                best = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return best

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna