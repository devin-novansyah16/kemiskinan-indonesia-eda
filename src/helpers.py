"""
src/helpers.py
Utility functions untuk EDA Kemiskinan Indonesia
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_data(path_provinsi: str, path_timeseries: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load kedua dataset utama."""
    df = pd.read_csv(path_provinsi)
    df_ts = pd.read_csv(path_timeseries)
    return df, df_ts


def summary_stats(df: pd.DataFrame, col: str = 'persentase_miskin') -> dict:
    """Cetak statistik ringkas untuk kolom tertentu."""
    stats = {
        'mean': df[col].mean(),
        'median': df[col].median(),
        'std': df[col].std(),
        'min': df[col].min(),
        'max': df[col].max(),
        'provinsi_min': df.loc[df[col].idxmin(), 'provinsi'],
        'provinsi_max': df.loc[df[col].idxmax(), 'provinsi'],
    }
    return stats


def classify_kuadran(row: pd.Series, ipm_median: float, poverty_median: float) -> str:
    """Klasifikasikan provinsi ke dalam 4 kuadran berdasarkan IPM dan kemiskinan."""
    high_ipm = row['ipm'] >= ipm_median
    low_poverty = row['persentase_miskin'] <= poverty_median

    if high_ipm and low_poverty:
        return 'IPM Tinggi, Miskin Rendah'
    elif not high_ipm and not low_poverty:
        return 'IPM Rendah, Miskin Tinggi'
    elif high_ipm and not low_poverty:
        return 'IPM Tinggi, Miskin Tinggi'
    else:
        return 'IPM Rendah, Miskin Rendah'


def plot_correlation_matrix(df: pd.DataFrame, cols: list, labels: list, save_path: str = None):
    """Plot heatmap korelasi."""
    corr = df[cols].corr()
    corr.columns = labels
    corr.index = labels

    fig, ax = plt.subplots(figsize=(8, 6))
    mask = __import__('numpy').triu(__import__('numpy').ones_like(corr, dtype=bool))
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdYlGn',
                mask=mask, ax=ax, vmin=-1, vmax=1,
                linewidths=0.5, cbar_kws={'shrink': 0.8})
    ax.set_title('Heatmap Korelasi', fontweight='bold')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=150)
    plt.show()
