import hashlib, numpy as np
from typing import List

def embed_tokens(texts:List[str], dim:int=32, seed:int=13)->np.ndarray:
    rng = np.random.default_rng(seed)
    M = np.zeros((len(texts), dim), dtype=np.float32)
    for i,t in enumerate(texts):
        h = hashlib.sha1(t.encode()).digest()
        rng = np.random.default_rng(int.from_bytes(h[:4], "big") ^ seed)
        M[i] = rng.normal(size=dim)
    M /= np.linalg.norm(M, axis=1, keepdims=True) + 1e-6
    return M
