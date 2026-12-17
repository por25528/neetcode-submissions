class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        s_clean = ''.join(s_clean.split())
        l = 0
        r = len(s_clean) - 1
        while l < r:
            if s_clean[r] == s_clean[l]:
                l += 1
                r -= 1
            else:
                return False
        return True
        