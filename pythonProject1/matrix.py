import numpy
from random import random
#d
def create_by_hand(rows: int, columns: int):

    matr = [[0 for _ in range (columns)] for _ in range(rows)]
    for i in range(rows):
        for j in range(columns):
            value = input(f"Введите число на позицию {i}{j}: ")
            try:
                value = float(value)
            except ValueError:
                raise ValueError("Число введите")
            matr[i][j] = value
    return matr

def auto_create(rows, columns):
    matr = [[0 for _ in range(columns)] for _ in range(rows)]
    for i in range(rows):
        for j in range(columns):
            value = random() * 100
            matr[i][j] = value
    return matr

def show_matrix(matrix):
    for i in matrix:
        print(i)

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
    mask = numpy.any(matrix == 10, axis=1)
    row_indicies = numpy.where(mask)[0]
    if row_indicies.size == 0:
        return "Нет таких строк"
    rows = matrix[row_indicies]
    return rows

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
