class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counted = set()
        jk = s + t
        if len(s) != len(t):
            return False
        for i in s:
            if i not in t:
                return False
            if i in counted:
                continue
            counted.add(i)
            if jk.count(i) % 2 != 0:
                return False
        return True

        