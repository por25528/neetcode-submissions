class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        NumChar = set()
        l = 0
        seq = 0

        for i in range(len(s)):
            while s[i] in NumChar:
                NumChar.remove(s[l])
                l += 1
            NumChar.add(s[i])
            seq = max(len(NumChar),seq)

        return seq