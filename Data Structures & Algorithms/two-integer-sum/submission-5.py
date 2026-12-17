class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = []
        hashset = {}
        for idx, value in enumerate(nums):
            comp = target - value
            if comp in hashset:
                return [hashset[comp],idx]
            hashset[value] = idx