import numpy as np

def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    # pass
    # dict={}
    # dict_2={}
    # for i in range(len(categories)):
    #     if categories[i] in dict:
    #         dict[categories[i]]+=targets[i]
    #         dict_2[categories[i]]+=1

    #     else:
    #         dict[categories[i]]=targets[i]
    #         dict_2[categories[i]]=1

    # final=[]
    # for i in range(len(categories)):
    #     final.append(float(dict[categories[i]])/dict_2[categories[i]])

    # return final

    
    _, uni=np.unique(categories,return_inverse=True)
    sums=np.bincount(uni, weights=targets)
    count=np.bincount(uni)
    means=sums/count
    return means[uni]