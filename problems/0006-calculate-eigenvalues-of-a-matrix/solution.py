from math import sqrt
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a=matrix[0][0]
    b=matrix[0][1]
    c=matrix[1][0]
    d=matrix[1][1]
    determinant=a*d-b*c
    trace=a+d
    discriminant=trace**2-4*determinant
    eigenvalue_1=(trace+sqrt(discriminant))/2
    eigenvalue_2=(trace-sqrt(discriminant))/2

    return sorted([eigenvalue_1,eigenvalue_2],reverse=True)