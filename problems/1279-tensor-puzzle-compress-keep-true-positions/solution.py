import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    n=len(g)
    i=np.arange(n)
    a=(i[:,None]>=i[None,:]).astype(np.intp)
    C=a@g.astype(np.intp)
    result=np.zeros_like(v)
    result[C[g]-1]=v[g]
    return result
