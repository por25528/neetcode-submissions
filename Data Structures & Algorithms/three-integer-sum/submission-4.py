class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
            nums = sorted(nums) #sort make it easier
            res = []
            for i in range(len(nums)):
                if nums[i] > 0: #If i > 0 we will always produce a number higher than 0
                    break
                l = i + 1
                r = len(nums) - 1
                while l < r:
                    print(i,l,r)
                    threesum = nums[i] + nums[l] + nums[r]
                    if threesum > 0:
                        r -= 1
                    elif threesum < 0:
                        l += 1
                    else: #Number found
                        if [nums[i], nums[l], nums[r]] in res:
                            pass
                        else:
                            res.append([nums[i], nums[l], nums[r]])
                        l += 1
                        r -= 1
            return res



    