from pathlib import Path
BASE = Path(__file__).resolve().parent
FEATURES = ['PT08.S1(CO)','PT08.S2(NMHC)','PT08.S3(NOx)','PT08.S4(NO2)','PT08.S5(O3)','T','RH','AH']
TARGET = 'CO(GT)'
SEED = 42
CRITERES = {'R_min': .90, 'RMSE_max': .50, 'gain_min': 1.05, 'biais_normalise_max': .20}
