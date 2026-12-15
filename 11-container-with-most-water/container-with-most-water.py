class Solution(object):
    def maxArea(self, height):
        l=0
        r=len(height)-1
        max1=0
        while l<r:
            w=r-l
            min1=min(height[l],height[r])
            max1=max(max1,min1*w)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max1