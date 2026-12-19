class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for i in strs:
            counter = [0] * 26
            for char in i:
                counter[ord(char) - ord('a')] += 1
            groupkeys = tuple(counter)
            if groupkeys not in group:
                group[groupkeys] = []
            group[groupkeys].append(i)
        return list(group.values())