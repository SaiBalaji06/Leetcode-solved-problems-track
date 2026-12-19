class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        res = 0.0
        for i in range(len(nums)):
            mx = float("-inf")
            mn = float("inf")
            for j in range(i, len(nums)):
                mx = max(nums[j], mx)
                mn = min(nums[j], mn)

                res = res + (mx / mn)

                print(mx, mn)
        
        return res


        