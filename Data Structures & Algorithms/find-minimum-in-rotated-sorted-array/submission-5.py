class Solution:
    def findMin(self, nums: List[int]) -> int:
        minimum = float("infinity")
        for _ in range(len(nums)):
            minimum = min(nums.pop(),minimum)
        return minimum