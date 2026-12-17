class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        area = 0
        while l < r:
            if heights[l] < heights[r]:
                area = max(((r - l) * heights[l]),area)
                l += 1
            elif heights[r] < heights[l]:
                area = max(((r - l) * heights[r]),area)
                r -= 1
            else:
                area = max(((r - l) * heights[l]),area)
                l += 1
                r -= 1    
        return area