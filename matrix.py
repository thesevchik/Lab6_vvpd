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

def show_rows_with_ten():
    pass

def find_column_with_max_elem():
    pass

def change_by_secondary_diagonal():
    pass

