# Soft sensor CO

Mesures de référence CO(GT), pas de vérité terrain indépendante.

{
  "graine": 42,
  "lignes_brutes": 9357,
  "apprentissage": 2938,
  "validation": 552,
  "test": 3854,
  "MLP": {
    "R": 0.9219350630811987,
    "RMSE": 0.6280141934078377,
    "MAE": 0.43031001692883597,
    "biais": 0.12663468319551605,
    "biais_normalise": 0.08012769808405536
  },
  "lineaire": {
    "R": 0.9283367407357433,
    "RMSE": 0.871267815325314,
    "MAE": 0.7126619875612616,
    "biais": 0.6374725478437029,
    "biais_normalise": 0.4033587526067456
  },
  "criteres": {
    "R": true,
    "RMSE": false,
    "gain": true,
    "biais": true
  },
  "verdict": "NON VALIDE"
}