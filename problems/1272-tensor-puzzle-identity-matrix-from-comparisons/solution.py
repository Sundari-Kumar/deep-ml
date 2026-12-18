import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    a=np.arange(n)
    b=a[:,None]==a[None,:]
    return b.astype(np.float64)

