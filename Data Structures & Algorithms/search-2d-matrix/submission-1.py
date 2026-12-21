class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1
        row = -1

        while(top <= bottom):
            m = (bottom + top)//2
            if target == matrix[m][0]:
                row = m
                break;
            elif target > matrix[m][0]:
                top = m + 1
                row = m
            else:
                bottom = m - 1
        if row == -1:
            return False
        
        left, right = 0, len(matrix[0]) - 1
        column = -1
        while(left <= right):
            m = (right + left)//2
            if target > matrix[row][m]:
                left = m + 1
            elif target < matrix[row][m]:
                right = m - 1
            else:
                column = m
                break;
        
        if column == -1:
            return False
        return True
        