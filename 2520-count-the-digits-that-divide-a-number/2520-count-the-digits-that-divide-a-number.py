class Solution:
    def countDigits(self, num: int) -> int:
        cnt = 0
        number = num
        while num:
            if number % (num % 10) == 0:
                cnt += 1
            num //= 10
        
        return cnt
        