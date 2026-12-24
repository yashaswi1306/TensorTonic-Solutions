import math
import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    data=np.array(X,dtype=float)
    n_col=data.shape[0]

    mean=np.mean(data,axis=0)
    X_c=data-mean

    X_c_t=X_c.T
    cov_mat=np.dot(X_c_t,X_c)/(n_col-1)

    feature=np.sqrt(np.diag(cov_mat))
    R=cov_mat/(np.outer(feature,feature.T))
    return R