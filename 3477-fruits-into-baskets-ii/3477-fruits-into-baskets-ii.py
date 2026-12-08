class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        total=len(fruits)
        for i in range(len(fruits)):
            for j in range(len(fruits)):
                if fruits[i]<=baskets[j]:
                    total=total-1
                    baskets[j]=0
                    break
        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna