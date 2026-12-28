class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maxx = 0
        left, right = 0, len(heights)-1
        #loop
        while right > left:
            #min_val = min(heights[left],heights[right])
            area = (right-left) * min(heights[left],heights[right])
            maxx = max(maxx, area)
                
            if heights[left] < heights[right]:
                left += 1
            
            elif heights[left] >= heights[right]:
                right -= 1

        return maxx


