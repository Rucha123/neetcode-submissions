class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        t = 0
        b = len(matrix) - 1
        l = 0
        r = len(matrix[0]) - 1
        res = []

        while t <= b and l <= r:

            # Left to right
            for i in range(l, r+1):
                res.append(matrix[t][i])
            t += 1

            # Top to bottom
            for i in range(t, b+1):
                res.append(matrix[i][r])
            r -= 1

            # Right to left
            if t <= b:
                for i in range(r, l-1, -1):
                    res.append(matrix[b][i])
                b -= 1

            # Bottom to top
            if l <= r:
                for i in range(b, t-1, -1):
                    res.append(matrix[i][l])
                l += 1

        return res