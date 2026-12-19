class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for i in strs:
            counter = [0] * 26
            for char in i:
                counter[ord(char) - ord('a')] += 1
            keys = tuple(counter)
            if keys not in dict:
                dict[keys] = []
            dict[keys].append(i)
        return list(dict.values())