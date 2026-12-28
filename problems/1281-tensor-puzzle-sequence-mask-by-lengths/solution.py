import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    seq=values.shape[1]
    position=np.arange(seq)
    con=position<lengths[:,None]
    result=np.where(con,values,0)
    return result


