"""Pembersihan tabel dimensi."""

import numpy as np
import pandas as pd

from . import mappings
from .common import add_unknown_member, strip_columns, to_ratio

UNUSED_ADS = ["AD00036", "AD00037"]
CAMPAIGN_TEXT_COLUMNS = [
    "campaign_name", "objective", "campaign_type", "target_audience",
    "product_category_focus", "funnel_stage", "campaign_status",
]


def _to_rupiah(value):
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).lower().replace("rp", "").replace(",", "").replace(".", "").strip()
    try:
        return float(text)
    except ValueError:
        return np.nan


def clean_kol(df):
    df = df.copy()
    df["kol_name"] = df["kol_name"].str.strip().str.title()
    df["platform"] = df["platform"].replace(mappings.PLATFORM)
    df["engagement_rate"] = df["engagement_rate"].apply(to_ratio)
    df["rate_card"] = df["rate_card"].apply(_to_rupiah)
    return add_unknown_member(df, "kol_id", "NO_KOL", "kol_name", "Unknown KOL")


def clean_product(df):
    df = df.copy()
    df["margin_percentage"] = df["margin_percentage"].apply(to_ratio).astype(float)
    df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")
    for column in ["product_category", "stock_status"]:
        df[column] = df[column].astype(str).str.strip()
    return add_unknown_member(df, "product_id", "NO_PRODUCT", "product_name", "Unknown Product")


def _age_group(age):
    if pd.isna(age):
        return "Unknown"
    if age < 18:
        return "<18"
    for upper, label in [(24, "18-24"), (34, "25-34"), (44, "35-44"), (54, "45-54")]:
        if age <= upper:
            return label
    return "55+"


def clean_customer(df):
    df = df.copy()
    df["gender"] = df["gender"].replace(mappings.GENDER).fillna("Unknown")
    df["age"] = df["age"].mask((df["age"] <= 0) | (df["age"] > 100))
    df["age_group"] = df["age"].apply(_age_group)
    df["city"] = df["city"].replace(mappings.CUSTOMER_CITY).fillna("Unknown")
    df["province"] = df["province"].replace(mappings.PROVINCE).fillna("Unknown")
    df["loyalty_status"] = df["loyalty_status"].fillna("Non-Member")
    df["first_purchase_date"] = pd.to_datetime(df["first_purchase_date"], errors="coerce")
    for column in ["customer_segment", "acquisition_channel_id"]:
        df[column] = df[column].astype(str).str.strip()
    df["transaction_status"] = np.where(
        df["first_purchase_date"].notna(), "Sudah Transaksi", "Belum Transaksi"
    )
    return df


def clean_date(df):
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = strip_columns(df, ["quarter", "month_name", "day_name", "campaign_season"])
    df["month_id"] = df["date"].dt.strftime("%Y-%m")
    return df


def build_month(dates):
    columns = ["month_id", "year", "quarter", "month", "month_name"]
    return dates[columns].drop_duplicates().sort_values(["year", "month"])


def clean_ad_content(df):
    df = strip_columns(df)
    df = df[~df["ad_id"].isin(UNUSED_ADS)]
    return add_unknown_member(df, "ad_id", "NO_AD", "ad_name", "Unknown Ad")


def add_unknown_campaign(df):
    return add_unknown_member(df, "campaign_id", "NO_CAMPAIGN", "campaign_name",
                              "No Campaign / Organic")


def clean_campaign(df):
    df = df.copy()
    for column in ["start_date", "end_date"]:
        df[column] = pd.to_datetime(df[column], errors="coerce")
    for column in CAMPAIGN_TEXT_COLUMNS:
        df[column] = df[column].astype(str).str.strip()
    df["target_audience"] = df["target_audience"].replace(mappings.TARGET_AUDIENCE)
    df = df.drop_duplicates(subset="campaign_id")
    df = df[(df["end_date"] >= df["start_date"]) & (df["budget_planned"] > 0)]
    return add_unknown_campaign(df)


def clean_channel(df):
    return strip_columns(df)
