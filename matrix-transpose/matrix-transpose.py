import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # pass

    m=len(A)
    n=len(A[0])
    final=[]

    for i in range(n):
        l=[]
        for j in range(m):
            l.append(A[j][i])
        final.append(l)

    return final