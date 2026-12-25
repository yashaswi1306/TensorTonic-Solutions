import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    # Your code here
    # pass
    m=len(seqs)
    ans=[]
    if m==0:
        return np.empty((0,0),dtype=int)
    if max_len==None:
        max_len=0
        for i in range(m):
            max_len=max(max_len,len(seqs[i]))

    for i in range(m):
        diff=max_len-len(seqs[i])
        if diff<0:
            ans.append(seqs[i][0:max_len])
        else:
            ans.append(seqs[i]+[pad_value]*diff)
            # ans=

    return np.array(ans, dtype=int)