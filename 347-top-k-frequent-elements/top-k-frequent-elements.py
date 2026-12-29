class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        counts = {}
        for x in nums:
            if x not in counts:
                counts[x] = 0
            
            counts[x] += 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, c in counts.items():
            buckets[c].append(num)

        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
            
        
        

