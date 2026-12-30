class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hm = {}
        for s in arr:
            if s not in hm:
                hm[s] = 1
            else:
                hm[s] += 1
        

        res = ""
        for s in arr:
            if hm[s] == 1:
                k -= 1
            
            if k == 0:
                res = s
                break
        
        return res

        