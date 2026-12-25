import numpy as np

def apply_causal_mask(scores: np.ndarray, mask_value: float = -1e9) -> np.ndarray:
    """
    Returns a causally masked NumPy array matching the shape of scores.
    """
    # Write code here
    # pass
    scores=np.asarray(scores)
    mask=np.triu(np.ones(scores.shape,dtype=bool),k=1)
    return np.where(~mask,scores,mask_value)