class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        hm = {}
        for ch in magazine:
            if ch not in hm:
                hm[ch] = 1
            else:
                hm[ch] += 1
        
        n = len(ransomNote)

        for ch in ransomNote:
            if ch in hm and hm[ch] > 0:
                n -= 1
                hm[ch] -= 1
        
        if n == 0:
            return True
        return False
        