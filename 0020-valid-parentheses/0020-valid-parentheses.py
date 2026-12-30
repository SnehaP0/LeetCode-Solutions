class Solution:
    def isValid(self, s: str) -> bool:
        lefty = '({['
        righty = ')}]'
        stack = []
        for c in s:
            if c in lefty:
                stack.append(c)
            elif c in righty:
                if not stack:
                    return False
                if righty.index(c) != lefty.index(stack.pop()):
                    return False
        return not stack

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna