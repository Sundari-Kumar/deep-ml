def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    rows=len(matrix)
    cols=len(matrix[0])
    result=[]
    for row in range(rows):
        new_row=[]
        for col in range(cols):
            new_row.append((matrix[row][col])*scalar)
        result.append(new_row)
    return result
