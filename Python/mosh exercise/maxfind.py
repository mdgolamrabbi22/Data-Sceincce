def utilities(x):
    maxnumber = x[0]
    for i in x:
        if i > maxnumber:
            maxnumber = i
    return maxnumber
