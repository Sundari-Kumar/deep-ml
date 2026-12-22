def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    i=len(a)
    j=len(b)
    if len(a[0])!=j:
        return -1
    result=[]
    for row in range(i):
        total=0
        for col in range(j):
            total+=a[row][col]*b[col]
        result.append(total)
    return result

    