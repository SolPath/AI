import numpy as np, pickle, io, pathlib
from sklearn.ensemble import IsolationForest
from dataclasses import dataclass

@dataclass
class TrainedModel:
    path: str

def train_isoforest(X: np.ndarray, out:str)->TrainedModel:
    iso = IsolationForest(n_estimators=200, contamination=0.08, random_state=7)
    iso.fit(X)
    p = pathlib.Path(out)
    buf = io.BytesIO(); pickle.dump(iso, buf); p.write_bytes(buf.getvalue())
    return TrainedModel(str(p))
