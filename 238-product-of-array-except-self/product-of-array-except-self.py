class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        products = [1] * len(nums)

        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                prefix[0] = 1
                continue
            if i == 1:
                prefix[1] = nums[0]
                continue

            prefix[i] = nums[i-1] * prefix[i-1] 
        
        for i in reversed(range(len(nums))):
            if i == len(nums) - 1:
                suffix[len(nums) - 1] = 1
                continue
            if i == len(nums) - 2:
                suffix[len(nums) - 2] = nums[len(nums) - 1]
                continue
            
            suffix[i] = nums[i + 1] * suffix[i + 1]
        
        for i in range(len(nums)):
            products[i] = prefix[i] * suffix[i]
        
        return products


