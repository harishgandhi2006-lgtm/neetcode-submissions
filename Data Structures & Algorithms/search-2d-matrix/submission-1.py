class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bot = len(matrix)-1 
        x = 0
        y = len(matrix[0])-1 
        while top <= bot:
            mid_row = (top + bot) //2
            if target < matrix[mid_row][0]:
                bot = mid_row-1 
            elif target > matrix[mid_row][-1]:
                top = mid_row +1
            else:
                while x<= y:
                    mid = (x+y)//2
                    if target < matrix[mid_row][mid]:
                        y = mid -1
                    elif target > matrix[mid_row][mid]:
                        x = mid +1
                    else:
                        return True
                break
        return False