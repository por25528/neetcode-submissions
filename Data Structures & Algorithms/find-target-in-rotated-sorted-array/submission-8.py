class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            middle = (r + l) // 2
            # print(l,r)
            # print(middle)
            if target == nums[middle]:
                return middle
            if nums[l] <= nums[middle]:
                if target < nums[l] or target > nums[middle]:
                    l = middle + 1
                else:
                    r = middle - 1
            else:
                if target > nums[r] or target < nums[middle]:
                    r = middle - 1
                else:
                    l = middle + 1
                
        return -1