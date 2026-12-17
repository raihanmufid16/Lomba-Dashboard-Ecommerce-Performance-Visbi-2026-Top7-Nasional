"""Pembersihan fact_orders."""

import re

import numpy as np
import pandas as pd

from . import mappings

NON_REVENUE_STATUS = ["Cancelled", "Failed", "Pending"]


def _next_free_id(order_id, used_ids):
    prefix, number = re.match(r"([A-Za-z]+)(\d+)", order_id).groups()
    number = int(number) + 1
    while f"{prefix}{number:07d}" in used_ids:
        number += 1
    return f"{prefix}{number:07d}"


def renumber_duplicate_orders(df):
    used_ids, order_ids = set(), []
    for order_id in df["order_id"]:
        if order_id in used_ids:
            order_id = _next_free_id(order_id, used_ids)
        used_ids.add(order_id)
        order_ids.append(order_id)
    return df.assign(order_id=order_ids)


def clean_ids(df):
    df = df.copy()
    for column in ["customer_id", "product_id"]:
        df[column] = df[column].str.strip()
    df = df[(df["customer_id"] != "CUS999999") & (df["product_id"] != "PRD999")].copy()
    for column in ["session_id", "channel_id", "campaign_id"]:
        df[column] = df[column].astype(str).str.strip().replace("nan", None)
    df["campaign_id"] = df["campaign_id"].fillna("NO_CAMPAIGN")
    return df


def standardize_status(df):
    df = df.copy()
    df["payment_method"] = df["payment_method"].astype(str).str.strip()
    for column, mapping in [("order_status", mappings.ORDER_STATUS),
                            ("refund_status", mappings.REFUND_STATUS)]:
        df[column] = df[column].astype(str).str.lower().str.strip().replace(mapping)
    return df


def recalculate_net_revenue(df):
    revenue = df["gross_revenue"].astype(float) - df["discount_amount"].astype(float)
    return df.assign(
        net_revenue=np.where(df["order_status"].isin(NON_REVENUE_STATUS), 0.0, revenue)
    )


def standardize_shipping_city(df):
    city = df["shipping_city"].astype(str).str.strip().replace(mappings.SHIPPING_CITY)
    return df.assign(shipping_city=city.str.title())


def clean_orders(df):
    df = df.assign(order_date=pd.to_datetime(df["order_date"], errors="coerce", dayfirst=True))
    df = renumber_duplicate_orders(df)
    df = clean_ids(df)
    df = df[df["quantity"] > 0]
    df = standardize_status(df)
    df = recalculate_net_revenue(df)
    return standardize_shipping_city(df)
