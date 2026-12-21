import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    # pass
    total=0.0
    for i in x:
        total+=i
    n=len(x)
    mean=total/n

    final=0.0
    for i in x:
        final+=(i-mean)**2

    final/=n-1
    dict={}
    dict["variance"]=final
    dict["standard_deviation"]=math.sqrt(final)

    return dict