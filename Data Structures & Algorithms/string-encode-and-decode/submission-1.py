class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += word + '|'
        return encoded


    def decode(self, s: str) -> List[str]:
        decoded = []
        temp = ""
        for cha in s:
            if cha == '|':
                decoded.append(temp)
                temp = ""
            else:
                temp += cha
        return decoded

