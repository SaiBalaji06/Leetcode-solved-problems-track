class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        mod = (10 ** 9) + 7
        def pre_min(arr):
            res = []
            stack = []
            for i in range(len(arr)):
                while True:
                    if stack:
                        if stack[len(stack) - 1][0] < arr[i]:
                            res.append(stack[len(stack) - 1][1])
                            stack.append([arr[i], i])
                            break
                        else:
                            stack.pop()
                    else:
                        res.append(-1)
                        stack.append([arr[i], i])
                        break
            return res

        def next_min(arr):
            res = []
            stack = []
            for i in range(len(arr) - 1, -1, -1):
                while True:
                    if stack:
                        if stack[len(stack) - 1][0] <= arr[i]:
                            res.append(stack[len(stack) - 1][1])
                            stack.append([arr[i], i])
                            break
                        else:
                            stack.pop()
                    else:
                        res.append(len(arr))
                        stack.append([arr[i], i])
                        break
            return res

        preMin = pre_min(arr)
        nextMin = next_min(arr)

        res = 0
        for i in range(len(arr)):
            res += ((arr[i] % mod) * (i - preMin[i]) * (nextMin[(len(arr) - 1) - i] - i)) % mod
        
        return res % mod
        