class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def previous_max_min(nums, status):
            stack = []
            res = []
            if status == 1:
                for i in range(len(nums)):
                    while True:
                        if stack:
                            if nums[i] >= stack[len(stack) - 1][0]:
                                stack.pop()
                            else:
                                res.append(stack[len(stack) - 1][1])
                                stack.append([nums[i], i])
                                break
                        else:
                            res.append(-1)
                            stack.append([nums[i], i])
                            break
            else:
                for i in range(len(nums)):
                    while True:
                        if stack:
                            if nums[i] <= stack[len(stack) - 1][0]:
                                stack.pop()
                            else:
                                res.append(stack[len(stack) - 1][1])
                                stack.append([nums[i], i])
                                break
                        else:
                            res.append(-1)
                            stack.append([nums[i], i])
                            break
            return res

        def next_max_min(nums, status):
            stack = []
            res = []
            if status == 1:
                for i in range(len(nums) - 1, -1, -1):
                    while True:
                        if stack:
                            if nums[i] > stack[len(stack) - 1][0]:
                                stack.pop()
                            else:
                                res.append(stack[len(stack) - 1][1])
                                stack.append([nums[i], i])
                                break
                        else:
                            res.append(len(nums))
                            stack.append([nums[i], i])
                            break
            else:
                for i in range(len(nums) - 1, -1, -1):
                    while True:
                        if stack:
                            if nums[i] < stack[len(stack) - 1][0]:
                                stack.pop()
                            else:
                                res.append(stack[len(stack) - 1][1])
                                stack.append([nums[i], i])
                                break
                        else:
                            res.append(len(nums))
                            stack.append([nums[i], i])
                            break
            return res

        pre_max = previous_max_min(nums, 1)
        pre_min = previous_max_min(nums, 0)

        next_max = next_max_min(nums, 1)
        next_min = next_max_min(nums, 0)

        sum_max = 0
        sum_min = 0

        for i in range(len(nums)):
            sum_max += nums[i] * (i - pre_max[i]) * (next_max[(len(nums) - 1) - i] - i)
            sum_min += nums[i] * (i - pre_min[i]) * (next_min[(len(nums) - 1) - i] - i)

        return sum_max - sum_min
        