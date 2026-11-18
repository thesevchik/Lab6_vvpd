import numpy

def change_nums(matrix):
    matrix = numpy.array(matrix)
    matrix[matrix < 10] = 42
    return matrix

def substract_last_row(matrix):
    matrix = numpy.array(matrix)
    last_row = matrix[-1]
    newmatrix = matrix - last_row
    newmatrix[-1] = last_row
    return newmatrix

def show_rows_with_ten(matrix):
    matrix = numpy.array(matrix)
    row_indicies = numpy.where(matrix == 10)
    return int(row_indicies[0][0]) + 1, int(row_indicies[0][1]) + 1

def find_column_with_max_elem(matrix):
    matrix = numpy.array(matrix)
    column_sums = matrix.sum(axis=0)
    return matrix[:,column_sums.argmax()]

def change_by_secondary_diagonal(matrix):
    matrix = numpy.array(matrix)
    n = matrix.shape[0]
    for i in range(n):
        for j in range(n - i):
            matrix[i][j], matrix[n - 1 - j][n - 1 - i] = matrix[n - 1 - j][n - 1 - i], matrix[i][j]
    return matrix
