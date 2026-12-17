class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        Count_t, Count_s = {} , {}
        for i in range(len(s)):
            Count_s[s[i]] = 1 + Count_s.get(s[i],0)
            Count_t[t[i]] = 1 + Count_t.get(t[i],0)
        
        return Count_s == Count_t