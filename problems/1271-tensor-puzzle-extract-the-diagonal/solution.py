import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    n=len(A)
    b=np.arange(n)
    return A[b,b]
