class Solution:
    def minWindow(self, s: str, t: str) -> str:
        windowT = {}
        count = {}
        have = 0

        res = [-1,-1]
        resLen = float("infinity")

        for i in t:
            windowT[i] = windowT.get(i,0) + 1
        l = 0
        need = len(windowT)
        for r in range(len(s)):
            c = s[r]
            count[c] = count.get(c,0) + 1
            if c in windowT and count[c] == windowT[c]:
                have += 1        
            while have == need:
                if (r - l + 1) < resLen:
                    resLen = (r - l + 1)
                    res = [l,r]
                count[s[l]] = count.get(s[l],0) - 1
                if s[l] in windowT and count[s[l]] < windowT[s[l]]:
                    have -= 1
                l += 1
        return s[res[0]: res[1] + 1] if resLen != float("infinity") else ""
            