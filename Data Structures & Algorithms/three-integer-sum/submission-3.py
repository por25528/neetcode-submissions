class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        l = 0
        r = l + 1
        k = r + 1

        while l < len(nums) - 2:
            while k < len(nums):
                if nums[l] + nums[r] + nums[k] == 0:
                    if [nums[l], nums[r], nums[k]] in res:
                        pass
                    else:
                        res.append([nums[l], nums[r], nums[k]])
                k += 1
            if r > len(nums) -1:
                l += 1
                r = l + 1
                k = r + 1
            else:
                r += 1
                k = r + 1
        return res
    