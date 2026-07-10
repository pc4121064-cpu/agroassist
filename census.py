"""
census.py
---------
Farm Census / record-keeping module. Replaces the paper notebook a lot of
smallholder farmers currently rely on. Two simple CSV-backed tables:
one for crop records, one for livestock records. Pandas handles storage,
filtering, and summary statistics.
"""

import os
import pandas as pd
from datetime import date

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
CROP_FILE = os.path.join(DATA_DIR, "crop_records.csv")
LIVESTOCK_FILE = os.path.join(DATA_DIR, "livestock_records.csv")

CROP_COLUMNS = [
    "date", "crop", "number_planted", "number_germinated",
    "number_diseased", "number_dead", "number_harvested", "number_sold",
]

LIVESTOCK_COLUMNS = [
    "date", "animal", "number_purchased", "births",
    "deaths", "sick_animals", "vaccinated_animals", "animals_sold",
]


def _ensure_file(path: str, columns: list[str]):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(path):
        pd.DataFrame(columns=columns).to_csv(path, index=False)


def load_crop_records() -> pd.DataFrame:
    _ensure_file(CROP_FILE, CROP_COLUMNS)
    return pd.read_csv(CROP_FILE)


def load_livestock_records() -> pd.DataFrame:
    _ensure_file(LIVESTOCK_FILE, LIVESTOCK_COLUMNS)
    return pd.read_csv(LIVESTOCK_FILE)


def add_crop_record(crop, planted, germinated, diseased, dead, harvested, sold):
    df = load_crop_records()
    new_row = {
        "date": date.today().isoformat(),
        "crop": crop,
        "number_planted": planted,
        "number_germinated": germinated,
        "number_diseased": diseased,
        "number_dead": dead,
        "number_harvested": harvested,
        "number_sold": sold,
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(CROP_FILE, index=False)
    return df


def add_livestock_record(animal, purchased, births, deaths, sick, vaccinated, sold):
    df = load_livestock_records()
    new_row = {
        "date": date.today().isoformat(),
        "animal": animal,
        "number_purchased": purchased,
        "births": births,
        "deaths": deaths,
        "sick_animals": sick,
        "vaccinated_animals": vaccinated,
        "animals_sold": sold,
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(LIVESTOCK_FILE, index=False)
    return df


def crop_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    numeric_cols = [c for c in CROP_COLUMNS if c not in ("date", "crop")]
    return df.groupby("crop")[numeric_cols].sum().reset_index()


def livestock_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    numeric_cols = [c for c in LIVESTOCK_COLUMNS if c not in ("date", "animal")]
    return df.groupby("animal")[numeric_cols].sum().reset_index()
