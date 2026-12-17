"""Fungsi bersama: baca, simpan, profil, dan pembersihan umum."""

from pathlib import Path

import numpy as np
import pandas as pd


def load_datasets(data_dir):
    datasets = {path.stem: pd.read_csv(path) for path in sorted(Path(data_dir).glob("*.csv"))}
    if not datasets:
        raise FileNotFoundError(f"Tidak ada berkas CSV di {data_dir}")
    return datasets


def save_table(df, output_dir, name):
    path = Path(output_dir) / f"{name}_cleaned.csv"
    df.to_csv(path, index=False)
    print(f"{path.name}: {len(df):,} baris, {df.shape[1]} kolom")
    return path


def profile(df):
    """Ringkasan tipe, nilai unik, nilai kosong, dan outlier (IQR) per kolom."""
    summary = pd.DataFrame({
        "tipe": df.dtypes.astype(str),
        "unik": df.nunique(),
        "kosong": df.isna().sum(),
    })
    numeric = df.select_dtypes("number")
    q1, q3 = numeric.quantile(0.25), numeric.quantile(0.75)
    iqr = q3 - q1
    outliers = (numeric < q1 - 1.5 * iqr) | (numeric > q3 + 1.5 * iqr)
    summary["outlier"] = outliers.sum().reindex(summary.index)
    return summary


def strip_columns(df, columns=None):
    df = df.copy()
    if columns is None:
        columns = df.select_dtypes(include="object").columns
    for column in columns:
        df[column] = df[column].str.strip()
    return df


def to_ratio(value):
    """'4.5%' atau 4.5 menjadi 0.045. Angka yang sudah numerik tidak diubah."""
    if isinstance(value, (int, float)):
        return float(value)
    try:
        number = float(str(value).strip().replace("%", ""))
    except ValueError:
        return np.nan
    return number / 100 if number > 1 else number


def add_unknown_member(df, key, key_value, name_column=None, name_value=None):
    """Tambahkan baris pengganti agar relasi ke tabel fakta tidak terputus."""
    if key_value in df[key].values:
        return df
    row = {}
    for column in df.columns:
        if column == key:
            row[column] = key_value
        elif column == name_column:
            row[column] = name_value
        elif pd.api.types.is_datetime64_any_dtype(df[column]):
            row[column] = pd.NaT
        elif pd.api.types.is_numeric_dtype(df[column]):
            row[column] = 0
        else:
            row[column] = "N/A"
    return pd.concat([df, pd.DataFrame([row])], ignore_index=True)
