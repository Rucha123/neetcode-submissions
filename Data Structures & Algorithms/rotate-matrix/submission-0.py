class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n=len(matrix)
        # for i in range(len(matrix)//2):
        #     matrix[i][i],matrix[n-1-i][n-1-i]=matrix[n-1-i][n-1-i],matrix[i][i]
           
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(len(matrix)):
            matrix[i] = matrix[i][::-1]

