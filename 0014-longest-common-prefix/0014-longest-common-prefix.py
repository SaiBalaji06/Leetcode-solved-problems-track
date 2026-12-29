class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
        s = strs[0]

        arr = [0] * len(strs[0])

        for word in strs:
            i = 0
            j = 0
            while i < len(word) and j < len(s):
                if s[j] == word[i]:
                    arr[i] += 1
                i += 1
                j += 1 

        res = ''
        for i in range(len(arr)):
            if arr[i] == len(strs):
                res += s[i]
            else:
                break
        
        return res
