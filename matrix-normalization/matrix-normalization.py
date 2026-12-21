import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    # pass

    matrix=np.array(matrix, dtype=float)
    
    if norm_type=="l1":
        total=np.sum(np.abs(matrix),axis=axis,keepdims=True)

    elif norm_type=="l2":
        total=np.sqrt(np.sum(matrix**2,axis=axis,keepdims=True))

    else:
        total=np.max(np.abs(matrix),axis=axis,keepdims=True)

    total=np.where(total==0,1,total)
    matrix/=total

    return matrix