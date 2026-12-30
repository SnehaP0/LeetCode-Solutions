class MinStack:

    def __init__(self):
        self._data = []
        self._mins = []  # stack of minimum values seen so far

    def push(self, value: int) -> None:
        self._data.append(value)
        if not self._mins or value <= self._mins[-1]:
            self._mins.append(value)

    def is_empty(self):
        return len(self._data) == 0

    def pop(self) -> None:
        if self.is_empty():
            raise IndexError('stack is empty')
        value = self._data.pop()
        if value == self._mins[-1]:
            self._mins.pop()

    def top(self) -> int:
        if self.is_empty():
            raise IndexError('stack is empty')
        return self._data[-1]

    def getMin(self) -> int:
        if self.is_empty():
            raise IndexError('stack is empty')
        return self._mins[-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna