import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    # Your code here
    rows,cols=A.shape
    k=np.arange(rows*cols)
    row_index=k//cols
    col_index=k%cols
    return A[row_index,col_index]

