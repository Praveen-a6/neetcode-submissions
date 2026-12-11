class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right= len(heights)-1
        maxi=0
        curr_len=0
        while left< right:
            curr_len=min(heights[left],heights[right])*(right-left)
            maxi=max(curr_len,maxi)

            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
                

        return maxi