def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    # Write code here
    # pass
    n=len(tokens)
    i=0
    ans=[]
    while (i<n):
        ans.append(tokens[i:i+chunk_size])
        if i+chunk_size>=n:
            break
        i+=chunk_size-overlap

    return ans
        