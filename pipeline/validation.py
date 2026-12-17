"""Pemeriksaan atribusi kanal pada fact_web_events. Data tidak diubah."""

import pandas as pd

UNTAGGED_ALLOWED = ["Organic", "Direct", "Referral"]

MEDIUM_BY_TYPE = {
    "Paid Social": "paid_social",
    "Paid Search": "cpc",
    "Organic Social": "organic_social",
    "Organic Search": "organic",
    "CRM": ["email", "whatsapp"],
    "Partnership": "affiliate",
    "Influencer": "influencer",
    "Paid Marketplace": "marketplace_cpc",
    "Direct": "direct",
}

# awalan campaign_name: channel_id yang sesuai
CAMPAIGN_PREFIX = {
    "Meta": "CH001",
    "Google": "CH002",
    "TikTok": "CH003",
    "Instagram": "CH004",
    "Email": "CH006",
    "WhatsApp": "CH007",
    "SEO": "CH008",
    "Affiliate": "CH009",
    "KOL": "CH010",
    "Marketplace": "CH011",
    "Direct": "CH012",
}


def validate_web_events(events, channels):
    """Hitung baris yang tidak konsisten untuk tiap aturan."""
    info = channels.set_index("channel_id")
    channel_type = events["channel_id"].map(info["channel_type"])
    paid_status = events["channel_id"].map(info["paid_or_organic"])
    untagged = events["campaign_id"] == "NO_CAMPAIGN"

    expected_medium = channel_type.map(MEDIUM_BY_TYPE)
    medium_ok = pd.Series(
        [medium in (expected if isinstance(expected, list) else [expected])
         for medium, expected in zip(events["utm_medium"], expected_medium)],
        index=events.index,
    )

    prefix = events["campaign_name"].str.split().str[0]
    expected_channel = prefix.map(CAMPAIGN_PREFIX)
    name_mismatch = (
        ~untagged & expected_channel.notna() & (expected_channel != events["channel_id"])
    )

    checks = {
        "Kanal berbayar tanpa campaign": untagged & (paid_status == "Paid"),
        "Tanpa campaign di luar Organic/Direct/Referral":
            untagged & ~paid_status.isin(UNTAGGED_ALLOWED),
        "utm_medium tidak sesuai kanal": ~medium_ok,
        "Nama campaign tidak sesuai kanal": name_mismatch,
    }
    result = pd.DataFrame({"baris": {name: int(mask.sum()) for name, mask in checks.items()}})
    result["persen"] = (result["baris"] / len(events) * 100).round(2)
    return result
