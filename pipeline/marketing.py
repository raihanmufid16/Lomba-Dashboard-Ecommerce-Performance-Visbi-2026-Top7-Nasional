"""Pembersihan fact_marketing_daily."""

import numpy as np
import pandas as pd

NON_NEGATIVE = ["spend", "revenue", "discount_amount", "refund_amount", "net_revenue"]

# nama flag: (nilai, batas yang tidak boleh dilampaui)
FUNNEL_RULES = {
    "flag_reach_gt_impressions": ("reach", "impressions"),
    "flag_clicks_gt_impressions": ("clicks", "impressions"),
    "flag_video_views_gt_impressions": ("video_views", "impressions"),
    "flag_sessions_gt_clicks": ("sessions", "clicks"),
    "flag_atc_gt_sessions": ("add_to_cart", "sessions"),
    "flag_checkout_gt_atc": ("checkout", "add_to_cart"),
    "flag_purchase_gt_checkout": ("purchases", "checkout"),
}

FINAL_COLUMNS = [
    "date_id", "date", "year", "quarter", "month", "month_name", "week", "day_of_week",
    "channel_id", "campaign_id", "ad_id", "kol_id", "is_kol_campaign",
    "impressions", "reach", "clicks", "video_views", "likes", "comments", "shares", "saves",
    "engagement_total", "leads", "sessions", "add_to_cart", "checkout", "purchases",
    "spend", "revenue", "net_revenue", "discount_amount", "refund_amount",
    "ctr", "cpc", "cpm", "conversion_rate", "roas",
    *FUNNEL_RULES,
]


def add_date_parts(df):
    date = pd.to_datetime(df["date_id"].astype(str), format="%Y%m%d", errors="coerce")
    return df.assign(
        date=date,
        year=date.dt.year,
        quarter=date.dt.quarter,
        month=date.dt.month,
        month_name=date.dt.month_name(),
        week=date.dt.isocalendar().week.astype(int),
        day_of_week=date.dt.day_name(),
    )


def remove_invalid_rows(df):
    df = df.assign(net_revenue=df["revenue"] - df["discount_amount"] - df["refund_amount"])
    valid = (
        (df["channel_id"] != "CH_META")
        & (df["campaign_id"] != "CMP9999")
        & (df[NON_NEGATIVE] >= 0).all(axis=1)
    )
    return df[valid]


def _safe_divide(numerator, denominator, multiplier=1):
    return (numerator / denominator.replace(0, np.nan) * multiplier).fillna(0)


def add_metrics(df):
    return df.assign(
        is_kol_campaign=df["kol_id"].notna(),
        kol_id=df["kol_id"].fillna("NO_KOL"),
        engagement_total=df["likes"] + df["comments"] + df["shares"] + df["saves"],
        ctr=_safe_divide(df["clicks"], df["impressions"]),
        cpc=_safe_divide(df["spend"], df["clicks"]),
        cpm=_safe_divide(df["spend"], df["impressions"], 1000),
        conversion_rate=_safe_divide(df["purchases"], df["sessions"]),
        roas=_safe_divide(df["revenue"], df["spend"]),
    )


def remove_funnel_anomalies(df):
    df = df.assign(**{flag: df[value] > df[limit]
                      for flag, (value, limit) in FUNNEL_RULES.items()})
    return df[~df[list(FUNNEL_RULES)].any(axis=1)]


def clean_marketing(df):
    df = add_date_parts(df)
    df = remove_invalid_rows(df)
    df = add_metrics(df)
    df = remove_funnel_anomalies(df)
    return df.drop_duplicates()[FINAL_COLUMNS]
