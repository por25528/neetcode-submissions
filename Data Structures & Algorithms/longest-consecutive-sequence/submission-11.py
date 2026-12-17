class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for i in nums:
            if i - 1 not in nums:
                length = 1
                current = i + 1
                while current in nums:
                    current += 1
                    length += 1
                longest = max(longest,length)
        
        return longest