class Solution:
    def dividePlayers(self, skill: list[int]) -> int:
        skill.sort()
        list2=[]
        target=skill[0]+skill[-1]
        for j in range(len(skill) // 2):
            if skill[j]+skill[len(skill)-j-1]==target:
                prod=skill[j]*skill[len(skill)-j-1]
                list2.append(prod)
            else:
                return -1
        return sum(list2)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna