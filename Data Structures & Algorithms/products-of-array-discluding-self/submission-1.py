class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        prefix = []
        postfix = []
        start = 1
        for i in nums:
            start *= i
            prefix.append(start)
        stop = 1
        for i in nums[::-1]:
            stop *= i
            postfix.append(stop)
        postfix = postfix[::-1]
        result = []
        prefix.insert(0,1)
        postfix.append(1)
        for i in range(len(nums)):
            pre_sum = prefix[i] * postfix[i+1]
            result.append(pre_sum)
        return result



            