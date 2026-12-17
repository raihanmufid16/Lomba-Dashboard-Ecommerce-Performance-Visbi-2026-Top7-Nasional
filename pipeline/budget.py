"""Pembersihan fact_budget."""

import pandas as pd


def parse_amount(value):
    """Ubah angka berformat Indonesia atau US (boleh berawalan Rp) menjadi float."""
    if pd.isna(value):
        return None
    text = str(value).strip().replace("Rp", "").replace(" ", "")
    if not text:
        return None
    if "." in text and "," in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        is_thousands = all(len(part) == 3 for part in text.split(",")[1:])
        text = text.replace(",", "" if is_thousands else ".")
    elif "." in text and all(len(part) == 3 for part in text.split(".")[1:]):
        text = text.replace(".", "")
    return pd.to_numeric(text, errors="coerce")


def clean_budget(df):
    df = df[(df["channel_id"] != "CH_META") & (df["campaign_id"] != "CMP9999")].copy()
    for column in ["planned_budget", "actual_spend"]:
        df[column] = df[column].apply(parse_amount).astype(float)
    return df
