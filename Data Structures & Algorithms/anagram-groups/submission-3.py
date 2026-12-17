class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for word in strs:
            order = [0] * 26
            for cha in word:
                position = ord(cha) - ord('a') 
                order[position] += 1
            key = tuple(order)
            if key in ans:
                ans[key].append(word)
            else:
                ans[key] = [word]
        out = []
        for i in ans.values():
            out.append(i)
        return out