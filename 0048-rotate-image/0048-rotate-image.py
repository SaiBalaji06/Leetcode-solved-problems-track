class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        cnt = len(matrix) - 1
        for i in range(len(matrix)):
            r = i + cnt
            for j in range(len(matrix)):
                if j == 0:
                    c = j + cnt
                if i != r and j != c:
                    matrix[i][j], matrix[r][c] = matrix[r][c], matrix[i][j]
                    r -= 1
                else:
                    break
            cnt -= 1
        
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                if j <= (len(matrix) - 1) // 2:
                    matrix[j][i], matrix[len(matrix) - j - 1][i] = matrix[len(matrix) - j - 1][i], matrix[j][i] 
                else:
                    break


        