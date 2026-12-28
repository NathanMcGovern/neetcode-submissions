class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        area = 0
        left, right = 0, len(heights)-1
        #loop
        while right > left:
            min_val = min(heights[left],heights[right])
            cur_area = (right-left) * min_val
            
            if cur_area >= area:
                area = cur_area
                
            if min_val == heights[left]:
                left += 1
            
            elif min_val == heights[right]:
                right -= 1

        return area


