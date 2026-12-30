class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        max_area,min_h=0,0
        while 1<r:
            w=r-l
            min_h=min(heights[l],heights[r])
            #print(min_h)
            max_area=max(max_area,min_h*w)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return max_area           