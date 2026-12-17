class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        for idx, value in enumerate(nums):
            find = target - value
            if find in hashset:
                return [hashset[find],idx]
            hashset[value] = idx
        return None
            
