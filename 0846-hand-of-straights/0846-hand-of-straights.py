class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        hand.sort()
        if len(hand)%groupSize !=0:
            return False
        while hand:
            first = hand[0]
            for x in range(first, first + groupSize):
                if x not in hand:
                    return False
                hand.remove(x)
        return True





# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna