import math

def perplexity(prob_distributions: list, actual_tokens: list) -> float:
    """
    Returns the sequence perplexity.
    """
    # Write code here
    # pass
    total=0.0
    n=len(prob_distributions)
    for i in range(n):
        total+=np.log(prob_distributions[i][actual_tokens[i]])
    H=total/(-1*n)

    return np.round(math.exp(H),4)