import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    # pass
    m=len(X)
    n=len(X[0])
    
    for i in range(n):
        total=0.0
        for j in range(m):
            total+=X[j][i]
            mean=total/(m)
        for j in range(m):
                # total+=X[j][i]
            # mean=total/(m)
            X[j][i]-=mean


    X_t=[]

    for i in range(n):
        l=[]
        for j in range(m):
            l.append(X[j][i])

        X_t.append(l)

    X=np.array(X)
    X_t=np.array(X_t)
    final=X_t@X
    final/=m-1

    return final