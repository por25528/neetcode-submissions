class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        prev = 0
        nums_sort = sorted(nums)
        for i in nums_sort:
            if i == prev:
                return True
            prev = i
        return False

        