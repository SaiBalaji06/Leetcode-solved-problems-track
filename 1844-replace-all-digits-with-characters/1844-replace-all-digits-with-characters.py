class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            if s[i].isdigit():
                a = chr(ord(s[i - 1]) + int(s[i]))
                res = res + a
            else:
                res = res + s[i]
        
        return res

        