import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    # pass
    dict={}
    dict["mean"]=p
    q=1-p
    dict["variance"]=p*q

    l=[]
    for i in x:
        if i==0:
            l.append(q)
        else:
            l.append(p)

    dict["pmf"]=l

    return dict