import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    # pass
    eigen=np.linalg.eigvals(matrix)
    eigen=eigen.real
    return np.sort(eigen)