def diff_ratios(rows):
    ratios={}
    for i in range(1,len(rows)):
        ratios[rows[i][0]]=rows[i][1]/rows[i-1][1]
    return ratios