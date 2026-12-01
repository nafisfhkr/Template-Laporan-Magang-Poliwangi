"""Contoh skrip Python pendukung laporan magang."""

import pandas as pd


def ringkas_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Mengembalikan ringkasan jumlah baris dan nilai kosong per kolom."""
    ringkasan = pd.DataFrame(
        {
            "jumlah_baris": len(df),
            "nilai_kosong": df.isna().sum(),
            "tipe_data": df.dtypes.astype(str),
        }
    )
    return ringkasan
