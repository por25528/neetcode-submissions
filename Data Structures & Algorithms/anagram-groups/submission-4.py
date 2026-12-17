class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for i in strs:
            count = [0] * 26
            for j in i:
                count[ord(j) - ord('a')] += 1
            group[tuple(count)].append(i)
        answer = []
        for i in group.values():
            answer.append(i)
        return answer