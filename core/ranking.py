def rank(rows):
    rows=sorted(rows,key=lambda x:x[1])
    return [(c,o,i+1) for i,(c,o) in enumerate(rows)]