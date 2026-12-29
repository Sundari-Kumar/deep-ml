import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    # Your code here
    n=np.arange(n_bins)
    b=n[:,None]==a[None,:]
    c=b.sum(axis=1)
    return c

