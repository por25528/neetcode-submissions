class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        r = 0
        occured = set()
        longest = 0



        while r < len(s):
            if s[r] in occured:
                longest = max(longest,r-l)
                occured.remove(s[l])
                l += 1
            else:
                occured.add(s[r])
                r += 1
                longest = max(longest,r-l)

        return longest