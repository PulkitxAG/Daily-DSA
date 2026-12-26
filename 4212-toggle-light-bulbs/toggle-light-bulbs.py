class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = {}
        for i in bulbs:
            count[i] = count.get(i, 0) + 1
        return sorted([i for i in count if count[i] % 2 == 1])