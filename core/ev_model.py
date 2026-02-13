def estimate_prob(odds,rank):
    implied=1/odds
    adj=max(0.65,1.25-rank*0.1)
    return min(implied*adj,0.9)