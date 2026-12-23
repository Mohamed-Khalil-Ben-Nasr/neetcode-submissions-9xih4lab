class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        leftRow, rightRow = 0, len(matrix)-1
        while leftRow <= rightRow:
            midRow = (leftRow + rightRow) // 2
            if matrix[midRow][0] <= target <= matrix[midRow][-1]:
                leftCol, rightCol = 0, len(matrix[0])-1
                while leftCol <= rightCol:
                    midCol = (leftCol + rightCol) // 2
                    if matrix[midRow][midCol] == target:
                        return True
                    elif matrix[midRow][midCol] > target:
                        rightCol = midCol - 1
                    else:
                        leftCol = midCol + 1
                return False
            elif target < matrix[midRow][0]:
                rightRow = midRow - 1
            else:
                leftRow = midRow + 1
        
        return False