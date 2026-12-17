class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:


        prefix = 1
        postfix = 1
        result = [0] * len(nums) #really cool technique using [0] * len
        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]

        for i in range(-1,-len(nums)-1,-1):
            result[i] *= postfix
            postfix *= nums[i]
    
        return result