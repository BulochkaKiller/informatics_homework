def minor(M, i, j):
    A = []
    for row in (M[:i] + M[i+1:]):
        A.append(row[:j] + row[j+1:])
    return Matrix(A)


class Matrix:
    def __init__(self, data):
        self.data = [list(row) for row in data]
        self.string = len(self.data)
        self.column = len(self.data[0])

    '''def zero_matrix(self, N, M):
        return Matrix([[0 for i in range(M)] for j in range(N)])'''
    def zero_matrix(n, m):
        return Matrix([[0] * m for i in range(n)])

    def __str__(self):
        return str(self.data)

    def element(self, s1, s2):
        return self.data[s1-1][s2-1]

    def __add__(self, addend):
        if self.column == addend.column and self.string == addend.string:
            res = []
            help = []
            for i in range(self.string):
                for j in range(self.column):
                    help.append(self.data[i][j] + addend.data[i][j])
                res.append(help)
                help = []
            return Matrix(res)
        return "error"

    def __mul__(self, factor):
        if isinstance(factor, (int, float)):
            return Matrix([[self.data[i][j] * factor for j in range(self.column)] for i in range(self.string)])

        if self.column == factor.string:
            res = []
            help = []
            for i in range(self.string):
                for j in range(factor.column):
                    help.append(sum(self.data[i][k] * factor.data[k][j] for k in range(self.column)))
                res.append(help)
                help = []
            return Matrix(res)
        return "error"

    def __rmul__(self, factor):
        if isinstance(factor, (int, float)):
            return Matrix([[self.data[i][j] * factor for j in range(self.column)]for i in range(self.string)])
        return "error"

    def det(self):
        if not (self.column == self.string):
            return "error"
        if self.column == 1:
            return self.data[0][0]
        if self.column == 2:
            return (self.data[0][0] * self.data[1][1] -
                    self.data[0][1] * self.data[1][0])

        determinant = 0
        for i in range(self.column):
            determinant += ((-1) ** i * self.data[0][i] * (minor(self.data, 0, i).det()))
        return determinant


A = Matrix([[1, 2, 3], [4, 5, 6]])
B = Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
C = Matrix.zero_matrix(3,4)
print()
