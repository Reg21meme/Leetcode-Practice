class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCounts = dict()
        tCounts = dict()

        for c in s:
            if sCounts.get(c, 0) == 0:
                sCounts[c] = 1
            else:
                sCounts[c] += 1
        for c in t:
            if tCounts.get(c, 0) == 0:
                tCounts[c] = 1
            else:
                tCounts[c] += 1
        
        return sCounts == tCounts