class Solution:
    def isValid(self, s: str) -> bool:

        close = {'}':'{',')':'(',']':'['}

        stack = []

        for i in s:
            if i in close:
                if close[i] in stack and close[i] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return False if stack else True

 