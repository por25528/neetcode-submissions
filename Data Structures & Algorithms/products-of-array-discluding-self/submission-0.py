class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        for i in range(len(nums)):
            sample = nums.copy()
            sample[i] = 1
            k = 1
            for j in sample:
                k *= j
            res.append(k)
        return res