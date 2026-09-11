class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        targetRow = None
        for row in matrix:
            if target >= row[0] and target <= row[-1]:
                targetRow = row
        if not targetRow:
            return False

        L, R = 0, len(targetRow) - 1

        while L <= R:
            mid = (L + R) // 2

            if target < targetRow[mid]:
                R = mid - 1
            elif target > targetRow[mid]:
                L = mid + 1
            else:
                return True
        return False
