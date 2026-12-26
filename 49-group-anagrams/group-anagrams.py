class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans = []
        h = []
        #store each string in strs into a hashmap
        for s in strs:
            counts = {}
            for c in s:
                counts[c] = counts.get(c, 0) + 1
            h.append(counts)
        #compare each hashmap and add it to its own group within ans
        used = [False] * len(strs)

        for i in range(len(strs)):
            if used[i] == True:
                continue
            group = []
            group.append(strs[i])
            used[i] = True

            for j in range(i, len(strs)):
                if used[j] != True and h[i] == h[j]:
                    group.append(strs[j])
                    used[j] = True

            ans.append(group)
        return ans


