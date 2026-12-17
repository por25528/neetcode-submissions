class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        amount_s , amount_t = {},{}

        for i in range(len(s)):
            amount_s[s[i]] = 1 + amount_s.get(s[i],0)
            amount_t[t[i]] = 1 + amount_t.get(t[i],0)
        
        if amount_s == amount_t:
            return True
        else:
            return False