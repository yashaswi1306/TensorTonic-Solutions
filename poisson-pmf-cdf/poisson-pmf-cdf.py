import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    # pass
    total=1
    x=1
    dict={}
    dict["pmf"]=math.exp(-lam)
    for i in range(1,k+1):
        x=x*(lam/i)
        if i==k:
            dict["pmf"]=x*math.exp(-lam)
        total+=x

    dict["cdf"]=total*math.exp(-lam)

    return dict