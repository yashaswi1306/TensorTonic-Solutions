import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    total=0.0
    for x,y in zip(a,b):
        total+=x*y

    mod_a=0.0
    for x in a:
        mod_a+=x*x

    mod_b=0.0
    for x in b:
        mod_b+=x*x

    final=math.sqrt(mod_a)*math.sqrt(mod_b)

    return total/final if total!=0 else 0
    # pass