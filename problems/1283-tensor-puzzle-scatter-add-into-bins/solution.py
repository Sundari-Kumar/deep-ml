import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    # Your code here
    n=np.arange(n_bins)
    mask=indices[:,None]==n[None,:]
    weighted=mask*values[:,None]
    out=weighted.sum(axis=0)
    return out
