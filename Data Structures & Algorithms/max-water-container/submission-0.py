class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        surface_max=0
        while(i<j):
            heights_min=min(heights[i],heights[j])
            surface=(j-i)*heights_min
            surface_max=max(surface_max,surface)
            if heights_min==heights[i]:
                i+=1
            else:
                j-=1
        return surface_max