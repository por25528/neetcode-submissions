class Solution:
    def maxArea(self, heights: List[int]) -> int:
        water_amount = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            if heights[l] < heights[r]:
                water_amount = max(heights[l] * (r - l), water_amount)
                l += 1
            elif heights[r] < heights[l]:
                water_amount = max((r - l) * heights[r], water_amount)
                r -= 1
            else:
                water_amount = max((r - l) * heights[l], water_amount)
                l += 1
                r -= 1
        return water_amount
