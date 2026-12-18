class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []
        for  i, h in enumerate(heights):
            t_i = i
            while stack and stack[-1][1] >= h:
                t_i, t_h = stack.pop()
                w = i - t_i
                max_area = max(max_area, t_h * w)
            
            stack.append((t_i, h))
        
        print(stack)

        for i, h in stack:
            w = len(heights) - i
            max_area = max(max_area, h * w)
        
        return max_area


            





