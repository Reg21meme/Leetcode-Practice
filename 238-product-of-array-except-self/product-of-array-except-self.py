class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        products = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                products[0] = 1
                continue

            products[i] = products[i-1] * nums[i-1]
        ## suffix = 4
        ## nums = [1,2,3,4]
        ## [1, 1, 2, 6]

        suffix = 1
        for i in reversed(range(len(nums))):
            if i == len(nums) - 1:
                products[i] = products[i]
                suffix = nums[i]
                continue
            
            products[i] = products[i] * suffix
            suffix *= nums[i]
        
        return products


