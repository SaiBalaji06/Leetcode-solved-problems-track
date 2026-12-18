class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        ln = len(flowerbed)
        if ln == 1:
            if flowerbed[0] == 0:
                if n > 0:
                    return True

        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                if i == 0:
                    if ln > 1 and flowerbed[i + 1] == 0:
                        if n > 0:
                            flowerbed[i] = 1
                            n = n - 1
                elif i == len(flowerbed) - 1:
                    if ln > 1 and flowerbed[i - 1] == 0:
                        if n > 0:
                            flowerbed[i] = 1
                            n = n - 1
                else:
                    if ln > 1 and (flowerbed[i + 1] == 0 and flowerbed[i - 1] == 0):
                        if n > 0:
                            flowerbed[i] = 1
                            n = n - 1
        
        if n:
            return False
        return True

                

        