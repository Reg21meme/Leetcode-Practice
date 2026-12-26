class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest = 1
        s = set()
        
        if len(nums) == 0:
            return 0

        for x in nums:
            s.add(x)
        
        for x in s:
            curr = 1
            if (x-1 not in s):
                while (x+1 in s):
                    curr += 1
                    x += 1

            longest = max(longest, curr)

        return longest