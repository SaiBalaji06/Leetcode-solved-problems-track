class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hm = {}
        for ele in s:
            if ele not in hm:
                hm[ele] = 1
            else:
                hm[ele] += 1
        
        arr = sorted(list(hm.values()))
        
        res = 0
        for i in range(len(arr) - k):
            res += arr[i]

        return res

        