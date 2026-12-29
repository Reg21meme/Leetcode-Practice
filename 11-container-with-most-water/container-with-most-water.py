class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        area = min(height[l], height[r]) * (r - l)

        while l < r:
            if height[r] > height[l]:
                l +=1
                area = max(area, min(height[l], height[r]) * (r - l))
                continue

            if height[r] < height[l]:
                r -=1
                area = max(area, min(height[l], height[r]) * (r - l))
                continue
            
            if height[r] == height[l]:
                l +=1
                area = max(area, min(height[l], height[r]) * (r - l))

        return area