class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i , j in enumerate(temperatures):
            while stack and j > stack[-1][0]:
                stackVal , stackIdx = stack.pop()
                res[stackIdx] = i - stackIdx
            stack.append([j,i])
        return res