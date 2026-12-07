"""Indicateurs pédagogiques de qualité de l'air, non destinés à la sécurité."""
import pandas as pd

REFERENCES = {1: 35.0, 8: 10.0, 24: 4.0}

def moyennes_horaires(dates, valeurs):
    s = pd.Series(list(valeurs), index=pd.to_datetime(dates), dtype=float).sort_index()
    # Une heure manquante reste NaN : aucune moyenne sur une fenêtre incomplète.
    s = s.asfreq('h')
    return pd.DataFrame({h: s.rolling(h, min_periods=h).mean() for h in REFERENCES})
