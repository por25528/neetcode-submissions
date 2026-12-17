class Solution:
    def isValid(self, s: str) -> bool:
        stuff = {'}':'{',']':'[',')':'('}
        stack = []
        for i in s:
            if i in stuff:
                if stuff[i] in stack and stack[-1] == stuff[i]: #add and stuff[i] in stack 
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        
        return True if len(stack) == 0 else False