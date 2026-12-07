import numpy as np
from config import CRITERES

def metriques(y,p):
    y=np.asarray(y); p=np.asarray(p); e=y-p
    return dict(R=float(np.corrcoef(y,p)[0,1]), RMSE=float(np.sqrt(np.mean(e**2))), MAE=float(np.mean(abs(e))), biais=float(e.mean()), biais_normalise=float(abs(e.mean())/max(y.std(),1e-9)))

def verdict(m,l):
    c=CRITERES
    return {'R':m['R']>=c['R_min'],'RMSE':m['RMSE']<=c['RMSE_max'],'gain':l['RMSE']/max(m['RMSE'],1e-9)>=c['gain_min'],'biais':m['biais_normalise']<=c['biais_normalise_max']}
