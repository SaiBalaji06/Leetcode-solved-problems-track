class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        return ((len(nums) - 1) // 2) + 1
        # res = len(nums) - 1
        # res = (res // 2) + 1

        # return res
        
        