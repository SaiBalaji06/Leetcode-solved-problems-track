class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        res = ""
        cnt = 0

        while i < len(word1) and j < len(word2):
            if cnt % 2 == 0:
                res = res + word1[i]
                i += 1
            else:
                res = res + word2[j]
                j += 1
            cnt += 1
        
        while i < len(word1):
            res = res + word1[i]
            i += 1
        
        while j < len(word2):
            res = res + word2[j]
            j += 1
        
        return res
            



        