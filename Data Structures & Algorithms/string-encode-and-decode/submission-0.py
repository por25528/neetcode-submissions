class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for i in strs:
            encode += i
            encode += '5$:'
        return encode        

    def decode(self, s: str) -> List[str]:
        decode = s.split('5$:')
        return decode[:-1]