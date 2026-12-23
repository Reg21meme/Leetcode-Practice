class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCounts = dict()
        tCounts = dict()

        for c in s:
            sCounts[c] = sCounts.get(c,0) + 1
        for c in t:
            tCounts[c] = tCounts.get(c,0) + 1
        
        return sCounts == tCounts