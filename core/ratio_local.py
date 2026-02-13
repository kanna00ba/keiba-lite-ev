def calc_ratio(odds_list):
    """順位前差比率"""
    ratios = []
    for i in range(1, len(odds_list)):
        ratios.append(round(odds_list[i]/odds_list[i-1], 2) if odds_list[i-1] != 0 else None)
    return ratios

def calc_quinella_ratio(quinella_dict):
    """馬連組み合わせ別順位前差比率"""
    keys = sorted(quinella_dict.keys())
    ratios = {}
    for i in range(1, len(keys)):
        prev = quinella_dict[keys[i-1]]
        curr = quinella_dict[keys[i]]
        ratios[keys[i]] = round(curr/prev, 2) if prev != 0 else None
    return ratios

def get_color_for_ratio(r):
    """急上昇=緑 / 急下降=赤"""
    if r is None:
        return ""
    elif r >= 2.0:
        return "red"
    elif r <= 0.5:
        return "green"
    else:
        return ""