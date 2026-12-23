class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        location = dict()

        for i in range(len(nums)):
            location[nums[i]] = i

        for i in range(len(nums)):
            a = target - nums[i]
            if a in location and location[a] != i:
                return [i, location[a]]
            
        