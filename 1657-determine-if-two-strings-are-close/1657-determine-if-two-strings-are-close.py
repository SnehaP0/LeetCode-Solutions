class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        list1=[]
        list2=[]
        for i in word2:
            list2.append(i)
        for i in word1:
            list1.append(i)
        if len(list1)!=len(list2):
            return False

        if all(ch in word2 for ch in list1):
            if all(c in word1 for c in list2):
                return sorted(word1.count(c) for c in set(word1)) == sorted(word2.count(c) for c in set(word2))
            else:
                return False

        return False           

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna