import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    a=np.arange(n)
    b=a[:,None]<=a[None,:]
    return b.astype(np.float64)

