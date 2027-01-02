class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        l, r = 0, len(matrix[0])*len(matrix) - 1

        while l <= r:
            mid = (l + r) // 2
            row = mid // len(matrix[0])
            col = mid % len(matrix[0])

            if matrix[row][col] == target:
                return True
            if matrix[row][col] < target:
                l = mid + 1
            else:
                r = mid - 1
            
        return False
