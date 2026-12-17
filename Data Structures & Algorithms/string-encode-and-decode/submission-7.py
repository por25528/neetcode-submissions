class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += str(len(word)) + '#' + word
        return encoded


    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length_str = int(s[i:j])
            i = j
            j += length_str
            decoded.append(s[i + 1 :j + 1])
            i += length_str + 1
        return decoded



