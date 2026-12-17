class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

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

 