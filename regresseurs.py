from config import FEATURES, TARGET

def decouper(d):
    # 50% développement (40% apprentissage + 10% validation), 50% test.
    a,b = int(.4*len(d)), int(.5*len(d))
    return tuple(x.dropna(subset=FEATURES+[TARGET]) for x in (d.iloc[:a],d.iloc[a:b],d.iloc[b:]))
