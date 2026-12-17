class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        consec = 1
        temp_sec = 1
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                continue
            if nums[i] - nums[i-1] == 1:
                temp_sec +=1
                consec = max(temp_sec,consec)
                continue
            else:
                temp_sec = 1
        return consec