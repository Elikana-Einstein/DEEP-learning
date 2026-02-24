import random
class Matrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = [[random.uniform(-0.5, 0.5) for _ in range(cols)] for _ in range(rows)]
    
    @staticmethod
    def matrix_fromArray(arr):
        m = Matrix(len(arr), 1)
        for i in range(len(arr)):
            m.data[i][0] = arr[i]
        return m
    
    @staticmethod
    def dot(a, b):
        if isinstance(a, Matrix) and isinstance(b, Matrix):
            if a.cols != b.rows:
                raise ValueError("Incompatible matrix sizes for dot product")
            result = Matrix(a.rows, b.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    sum = 0
                    for k in range(a.cols):
                        sum += a.data[i][k] * b.data[k][j]
                    result.data[i][j] = sum
            return result
    
    @staticmethod
    def add_elementwise(a,b):
        if isinstance(a, Matrix) and isinstance(b, Matrix):
            if a.rows != b.rows or a.cols != b.cols:
                raise ValueError("Incompatible matrix sizes for element-wise addition")
            result = Matrix(a.rows, a.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = a.data[i][j] + b.data[i][j]
            return result
    
    @staticmethod
    def map_func(a,func):
        if isinstance(a, Matrix):
            result = Matrix(a.rows, a.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = func(a.data[i][j])
            return result

    @staticmethod
    def subtract_elemenwise(a,b):
        if isinstance(a, Matrix) and isinstance(b, Matrix):
            if a.rows != b.rows or a.cols != b.cols:
                raise ValueError("Incompatible matrix sizes for element-wise subtraction")
            result = Matrix(a.rows, a.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = a.data[i][j] - b.data[i][j]
            return result
    
    @staticmethod
    def scale(a,b):
        if isinstance(a, Matrix) and isinstance(b, (int, float)):
            result = Matrix(a.rows, a.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = a.data[i][j] * b
            return result
        
    @staticmethod
    def multiply_elementwise(a,b):
        if isinstance(a,Matrix) and isinstance(b,Matrix):
            if a.rows != b.rows or a.cols != b.cols:
                raise ValueError("Incompatible matrix sizes for element-wise multiplication")
            result = Matrix(a.rows, a.cols)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = a.data[i][j] * b.data[i][j]
            return result
    
    @staticmethod
    def transpose(a):
        if isinstance(a, Matrix):
            result = Matrix(a.cols, a.rows)
            for i in range(result.rows):
                for j in range(result.cols):
                    result.data[i][j] = a.data[j][i]
            return result
        
    def __str__(self):
        return '\n'.join(['\t'.join([f'{item:.6f}' for item in row]) for row in self.data])
    

if __name__ == "__main__":
    m = Matrix.matrix_fromArray([1,0])
    print(m)