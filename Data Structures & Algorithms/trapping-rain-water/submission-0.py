class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        water_amount = 0
        l_max = height[0]
        r_max = height[len(height) - 1]

        while l < r:
            if height[l] < height[r]:
                l += 1
                if height[l] > l_max:
                    l_max = height[l]
                else:
                    water_amount += l_max - height[l]
            
            elif height[r] < height[l]:
                r -= 1
                if height[r] > r_max:
                    r_max = height[r]
                else:
                    water_amount += r_max - height[r]
            
            else:
                l += 1
                if height[l] > l_max:
                    l_max = height[l]
                else:
                    water_amount += l_max - height[l]
        return water_amount