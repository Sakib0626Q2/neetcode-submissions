class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            False
        return sorted(s) == sorted(t)