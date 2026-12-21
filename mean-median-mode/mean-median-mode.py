from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    # pass
    dict={}
    dict_2={}
    total=0.0
    n=len(x)
    for i in x:
        total+=i
        if i in dict_2:
            dict_2[i]+=1
        else:
            dict_2[i]=1
            
    dict["mean"]=total/n
    x.sort()
    if n%2==0:
        dict["median"]=(x[n//2]+x[n//2 -1])/2
    else:
        dict["median"]=x[n//2]

    max_val=max(dict_2.values())
    max_keys=[k for k,v in dict_2.items() if v==max_val]
    dict["mode"]=min(max_keys)

    return dict