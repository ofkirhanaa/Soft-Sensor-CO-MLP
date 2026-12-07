import pandas as pd
import numpy as np
from config import BASE, FEATURES, TARGET

def charger():
    d = pd.read_csv(BASE/'data/AirQualityUCI.csv', sep=';', decimal=',')
    d['DateHeure'] = pd.to_datetime(d.Date+' '+d.Time, format='%d/%m/%Y %H.%M.%S', errors='coerce')
    d = d.dropna(subset=['DateHeure']).set_index('DateHeure').sort_index()
    return d[FEATURES+[TARGET]].apply(pd.to_numeric, errors='coerce').replace(-200, np.nan)
