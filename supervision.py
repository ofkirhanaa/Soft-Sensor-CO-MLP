import numpy as np

def calibrer(y,p):
    e=np.asarray(y)-p; mu=float(np.median(e)); sigma=max(float(1.4826*np.median(abs(e-mu))),.01)
    return mu,sigma

def rejouer(y,p,mu,sigma):
    pos=neg=0.; sorties=[]; alarmes=[]; gel=0; precedent=None
    for mesure,est in zip(y,p):
        if np.isfinite(mesure):
            gel=gel+1 if mesure==precedent else 0
            z=(mesure-est-mu)/sigma
            pos=max(0,pos+z-.5); neg=max(0,neg-z-.5)
            alarme=abs(z)>6 or max(pos,neg)>12 or gel>=6
            precedent=mesure
        else: alarme=True; pos=neg=0; gel=0; precedent=None
        sorties.append(est if alarme else mesure); alarmes.append(alarme)
        if alarme: pos=neg=0
    return np.array(sorties),np.array(alarmes)
