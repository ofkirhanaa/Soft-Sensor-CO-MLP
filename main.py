import argparse,json,joblib
import numpy as np
from config import *
from pretraitement import charger
from regresseurs import decouper
from modeles import entrainer,predire
from validation import metriques,verdict
from supervision import calibrer,rejouer

def run(seed=SEED):
    d=charger(); a,v,t=decouper(d); b=entrainer(a,v,seed)
    p=predire(b,t[FEATURES]); l=predire(b,t[FEATURES],'lin'); y=t[TARGET].to_numpy()
    m=metriques(y,p); ml=metriques(y,l); checks=verdict(m,ml)
    mu,sigma=calibrer(v[TARGET],predire(b,v[FEATURES])); b['calibration']=(mu,sigma)
    out=t.copy(); out['CO estime']=p; out['Erreur']=y-p; out['CO lineaire']=l
    out['CO publie'],out['Alarme']=rejouer(y,p,mu,sigma)
    folder=BASE/'resultats'; folder.mkdir(exist_ok=True)
    out.to_csv(folder/'comparaison.csv'); joblib.dump(b,folder/'modele.joblib')
    stats={'graine':seed,'lignes_brutes':len(d),'apprentissage':len(a),'validation':len(v),'test':len(t),'MLP':m,'lineaire':ml,'criteres':checks,'verdict':'VALIDE' if all(checks.values()) else 'NON VALIDE'}
    (folder/'metriques.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
    (folder/'rapport.md').write_text('# Soft sensor CO\n\nMesures de référence CO(GT), pas de vérité terrain indépendante.\n\n'+json.dumps(stats,indent=2),encoding='utf-8')
    print(json.dumps(stats,indent=2)); return stats
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--graine',type=int,default=SEED); run(parser.parse_args().graine)
