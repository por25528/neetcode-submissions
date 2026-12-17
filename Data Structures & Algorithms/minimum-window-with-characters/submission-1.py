class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return ""
        count = {}
        windowT = {}

        for i in t:
            windowT[i] = windowT.get(i,0) + 1
            
        need = 0
        have = len(windowT) 

        l = 0
        res = [-1,1]
        resLen = float("infinity")
        for r in range(len(s)):
            c = s[r]
            count[c] = count.get(c,0) + 1
            if c in windowT and count[c] == windowT[c]: # c in windowT  not count[c] in window T
                need += 1
                
            while need == have:
                if (r - l + 1) < resLen:
                    res = [l,r]
                    resLen = (r - l + 1)
                count[s[l]] -= 1
                if s[l] in windowT and  count[s[l]] < windowT[s[l]]:
                    need -= 1
                l += 1
        l,r = res
        return s[l:r+1] if resLen != float("infinity") else ""