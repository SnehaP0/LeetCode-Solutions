class Solution:
    def maximumTastiness(self, price: list[int], k: int) -> int:
        price.sort()

        def can(d):
            count = 1
            last = price[0]
            for p in price[1:]:
                if p - last >= d:
                    count += 1
                    last = p
            return count >= k

        lo, hi = 0, price[-1] - price[0]
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna