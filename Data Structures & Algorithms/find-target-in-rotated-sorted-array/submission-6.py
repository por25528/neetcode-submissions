class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0 , len(nums) - 1

        while l <= r:
            m = (l + r)//2
            #left sorted
            if nums[m] == target:
                return m
            if nums[m] >= nums[l]:
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                else:
                    r = m - 1
            #right sorted
            else:
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
                    
                    
        return -1