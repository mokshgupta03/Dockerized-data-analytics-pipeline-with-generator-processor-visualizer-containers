import pandas as pd
import numpy as np
import time
import os
from datetime import datetime

OUT_DIR = '/data/input'

os.makedirs(OUT_DIR, exist_ok=True)

def generate_once():
    n = 200
    data = {
        'timestamp': pd.date_range(datetime.now(), periods=n, freq='T').astype(str),
        'value': np.random.randint(1, 100, n),
        'category': np.random.choice(['A','B','C'], n, p=[0.5,0.3,0.2])
    }
    df = pd.DataFrame(data)
    path = os.path.join(OUT_DIR, 'latest.csv')
    df.to_csv(path, index=False)
    print(f"[generator] Wrote {path}")

if __name__ == '__main__':
    generate_once()
    while True:
        time.sleep(60)
        generate_once()
