class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x >= 70:
            return (t // slowRate) + x if (t // slowRate) + x <= 100 else 100
        elif (t // fastRate) + x < 70:
            return (t // fastRate) + x if (t // fastRate) + x <= 100 else 100
        else:
            y = 70 - x
            a = (t - (y * fastRate)) // slowRate
            return x + (y + a) if x + (y + a) <= 100 else 100

        