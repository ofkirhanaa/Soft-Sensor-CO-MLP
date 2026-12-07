import copy
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.linear_model import LinearRegression
from config import FEATURES, TARGET

def entrainer(a,v,seed):
    sx = StandardScaler().fit(a[FEATURES]); sy = StandardScaler().fit(a[[TARGET]])
    X = sx.transform(a[FEATURES]); V = sx.transform(v[FEATURES])
    y = sy.transform(a[[TARGET]]).ravel(); vy = sy.transform(v[[TARGET]]).ravel()
    essais=[]; meilleur=None; score=float('inf')
    # Arrêt anticipé chronologique, inspiré du chapitre 8 du tutoriel.
    for n in (8,13,20):
        m=MLPRegressor(hidden_layer_sizes=(n,),activation='tanh',learning_rate_init=.004,batch_size=64,random_state=seed)
        courbe=[]; best=float('inf'); attente=0
        for epoch in range(250):
            m.partial_fit(X,y)
            err=float(np.mean((m.predict(V)-vy)**2)); courbe.append(err)
            if err < best-1e-5:
                best=err; saved=copy.deepcopy(m); attente=0
            else: attente+=1
            if attente>=40: break
        essais.append({'neurones':n,'mse_validation_normalisee':best,'courbe':courbe})
        if best<score: score=best; meilleur=saved
    lin=LinearRegression().fit(X,y)
    return {'sx':sx,'sy':sy,'mlp':meilleur,'lin':lin,'essais':essais}

def predire(bundle,x,modele='mlp'):
    return bundle['sy'].inverse_transform(bundle[modele].predict(bundle['sx'].transform(x)).reshape(-1,1)).ravel()
