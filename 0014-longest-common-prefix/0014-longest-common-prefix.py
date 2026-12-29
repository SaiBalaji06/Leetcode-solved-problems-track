class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        arr = [0] * len(strs[0])

        for word in strs:
            i = 0
            j = 0
            while i < len(word) and j < len(strs[0]):
                if strs[0][j] == word[i]:
                    arr[i] += 1
                i += 1
                j += 1 

        ln = len(strs)

        res = ''
        for i in range(len(arr)):
            if arr[i] == ln:
                res += strs[0][i]
            else:
                break
        
        return res
