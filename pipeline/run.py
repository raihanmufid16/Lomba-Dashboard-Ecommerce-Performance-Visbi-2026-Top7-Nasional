"""Menjalankan seluruh tahap pembersihan."""

from pathlib import Path

from . import dimensions
from .budget import clean_budget
from .common import load_datasets, save_table
from .marketing import clean_marketing
from .orders import clean_orders
from .web_events import clean_web_events

CLEANERS = {
    "dim_kol": dimensions.clean_kol,
    "dim_product": dimensions.clean_product,
    "dim_customer": dimensions.clean_customer,
    "dim_date": dimensions.clean_date,
    "dim_ad_content": dimensions.clean_ad_content,
    "dim_campaign": dimensions.clean_campaign,
    "dim_channel": dimensions.clean_channel,
    "fact_orders": clean_orders,
    "fact_budget": clean_budget,
    "fact_marketing_daily": clean_marketing,
}


def run_pipeline(data_dir, output_dir):
    """Bersihkan semua tabel, simpan ke output_dir, dan kembalikan hasilnya."""
    raw = load_datasets(data_dir)
    missing = sorted({*CLEANERS, "fact_web_events"} - raw.keys())
    if missing:
        raise FileNotFoundError(f"Tabel tidak ditemukan: {missing}")

    cleaned = {name: cleaner(raw[name]) for name, cleaner in CLEANERS.items()}
    campaigns = dimensions.add_unknown_campaign(raw["dim_campaign"])
    cleaned["fact_web_events"] = clean_web_events(raw["fact_web_events"], campaigns)

    cleaned["dim_month"] = dimensions.build_month(cleaned["dim_date"])

    Path(output_dir).mkdir(parents=True, exist_ok=True)
    for name, table in cleaned.items():
        save_table(table, output_dir, name)
    return cleaned
