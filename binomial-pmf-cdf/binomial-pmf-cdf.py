import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    # pass
    dict={}
    sum=0.0
    q=1-p
    for i in range(k+1):
        prob=math.comb(n,i)*(p**i)*(q**(n-i))
        sum+=prob
        if i==k:
            dict["pmf"]=prob
    dict["cdf"]=sum

    return dict