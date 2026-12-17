"""Pembersihan fact_web_events."""

import pandas as pd

from . import mappings

# pola regex: format waktu
TIMESTAMP_FORMATS = {
    r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$": "%Y-%m-%d %H:%M:%S",
    r"^\d{2}/\d{2}/\d{4} \d{2}:\d{2}$": "%d/%m/%Y %H:%M",
    r"^\d{2}-\d{2}-\d{4} \d{2}:\d{2} [AP]M$": "%m-%d-%Y %I:%M %p",
}

MISSING_LABELS = {
    "campaign_id": "NO_CAMPAIGN",
    "ad_id": "NO_AD",
    "product_id": "NO_PRODUCT",
    "utm_campaign": "NO_CAMPAIGN",
}


def parse_timestamps(df):
    raw = df["event_timestamp"].astype(str)
    parsed = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    for pattern, time_format in TIMESTAMP_FORMATS.items():
        matched = raw.str.match(pattern)
        parsed[matched] = pd.to_datetime(raw[matched], format=time_format, errors="coerce")
    return df.assign(event_timestamp=parsed)


def fix_channels(df):
    source = df["utm_source"].str.lower().str.strip().str.rstrip("_")
    channel_id = source.map(mappings.SOURCE_TO_CHANNEL)
    channel_name = channel_id.map(mappings.CHANNEL_NAME)
    return df.assign(utm_source=source, channel_id=channel_id,
                     traffic_source=channel_name, channel_name=channel_name)


def standardize_device_and_city(df):
    city = df["city"].astype(str).str.strip()
    return df.assign(
        device=df["device"].map(mappings.DEVICE).fillna(df["device"]),
        city=city.str.lower().map(mappings.WEB_CITY).fillna(city),
    )


def clean_web_events(df, campaigns):
    """`campaigns` dipakai untuk menambahkan kolom campaign_name."""
    df = parse_timestamps(df)
    df = fix_channels(df)
    df = standardize_device_and_city(df)
    df = df.fillna(MISSING_LABELS)
    df = df.assign(is_new_user=df["is_new_user"].astype(bool))
    df = df[(df["campaign_id"] != "CMP9999") & (df["product_id"] != "PRD999")]
    return df.merge(campaigns[["campaign_id", "campaign_name"]], on="campaign_id", how="left")
