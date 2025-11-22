import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time
import os

IN_FILE = '/data/input/latest.csv'
OUT_DIR = '/data/output'
STATE_FILE = '/data/output/.last_mtime'

os.makedirs(OUT_DIR, exist_ok=True)

sns.set(style='whitegrid')

def file_mtime(path):
    try:
        return os.path.getmtime(path)
    except Exception:
        return None

def save_summary(df, path):
    summary = df.describe(include='all')
    summary.to_csv(path)

def make_plots(df, out_dir):
    plt.figure(figsize=(8,4))
    sns.histplot(df['value'], kde=True)
    plt.title('Distribution of value')
    hist_path = os.path.join(out_dir, 'hist.png')
    plt.savefig(hist_path, bbox_inches='tight')
    plt.close()

    plt.figure(figsize=(6,4))
    sns.boxplot(x='category', y='value', data=df)
    plt.title('Value by category')
    box_path = os.path.join(out_dir, 'boxplot.png')
    plt.savefig(box_path, bbox_inches='tight')
    plt.close()

    print(f"[processor] Saved plots: {hist_path}, {box_path}")

if __name__ == '__main__':
    print('[processor] Starting and watching for new CSV files...')
    last_mtime = None
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                last_mtime = float(f.read().strip())
        except Exception:
            last_mtime = None

    while True:
        m = file_mtime(IN_FILE)
        if m and (last_mtime is None or m > last_mtime):
            try:
                print('[processor] Detected new/updated CSV — processing...')
                df = pd.read_csv(IN_FILE)
                save_summary(df, os.path.join(OUT_DIR, 'summary.csv'))
                make_plots(df, OUT_DIR)
                last_mtime = m
                with open(STATE_FILE, 'w') as f:
                    f.write(str(last_mtime))
                print('[processor] Processing finished.')
            except Exception as e:
                print('[processor] Error during processing:', e)
        time.sleep(10)
