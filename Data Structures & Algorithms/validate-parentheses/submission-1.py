class Solution:
    def isValid(self, s: str) -> bool:
        close_end = {"}":"{","]":"[",")":"("}
        stack = []
        for i in s:
            if i in close_end:
                if stack and stack[-1] == close_end[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if not stack:
            return True 
        else:
            return False