import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    rows=len(a)
    cols=len(a[0])
    if rows*cols!=new_shape[0]*new_shape[1]:
        return []
    flat=[]
    for row in range(rows):
        for col in range(cols):
            flat.append(a[row][col])
    reshaped_matrix=[]
    k=0
    for i in range(new_shape[0]):
        new_row=[]
        for j in range(new_shape[1]):
            new_row.append(flat[k])
            k+=1
        reshaped_matrix.append(new_row)
    return reshaped_matrix