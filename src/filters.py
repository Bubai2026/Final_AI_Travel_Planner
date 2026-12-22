"""Pandas-based structured filtering for hotels and flights."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def _match(column: pd.Series, value: str) -> pd.Series:
    return column.str.lower() == value.strip().lower()


def filter_hotels(city: str, max_price: float | None = None, min_stars: int = 1) -> list[dict]:
    df = pd.read_csv(DATA / "hotels.csv")
    df = df[_match(df["city"], city) & (df["stars"] >= min_stars)]
    if max_price is not None:
        df = df[df["price_per_night"] <= max_price]
    return df.sort_values(["price_per_night", "stars"], ascending=[True, False]).head(5).to_dict("records")


def filter_flights(origin: str, destination: str, max_price: float | None = None) -> list[dict]:
    df = pd.read_csv(DATA / "flights.csv")
    df = df[_match(df["origin"], origin) & _match(df["destination"], destination)]
    if max_price is not None:
        df = df[df["price"] <= max_price]
    return df.sort_values("price").head(5).to_dict("records")
