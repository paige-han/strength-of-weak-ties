"""Load and clean KOPIS performance (ticketing) data, and build co-casting transactions.

The raw files are half-year exports from KOPIS (공연예술통합전산망), CP949-encoded,
one row per performance. They are not redistributed in this repo; see data/README.md.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations
from pathlib import Path

import pandas as pd

COLUMNS = {
    "전송사업자코드": "vendor_code", "전송사업자명": "vendor_name",
    "공연시설코드": "facility_code", "공연장코드": "venue_code",
    "공연코드": "show_code", "공연회차": "round", "공연일시": "datetime",
    "공연시작일자": "start_date", "공연종료일자": "end_date", "소요시간": "duration",
    "장르명": "genre", "세부장르명": "sub_genre", "공연지역명": "region",
    "출연진내용": "cast", "제작진내용": "crew", "기획제작사명": "producer",
    "원작자명": "original_author", "극작가명": "playwright",
    "오픈런 여부": "open_run", "판매페이지URL": "url",
}

TRUNCATION_MARK = " 등"  # KOPIS lists at most 7 names, then appends "등" ("etc.")


def load_raw(data_dir: str | Path = "data/raw") -> pd.DataFrame:
    """Read every half-year CSV (e.g. 2019_2nd.csv) and stack them."""
    frames = []
    for path in sorted(Path(data_dir).glob("*.csv")):
        frame = pd.read_csv(path, encoding="cp949")
        frame["half"] = path.stem  # e.g. "2021_1st"
        frames.append(frame)
    if not frames:
        raise FileNotFoundError(f"No CSV files in {data_dir}. See data/README.md.")
    return pd.concat(frames, ignore_index=True)


def _split_names(value) -> list[str]:
    if not isinstance(value, str):
        return []
    value = value.replace(TRUNCATION_MARK, "")
    # Names are comma-separated; spaces inside foreign names are dropped so that
    # "블라디미르 조" and "블라디미르조" match (same rule as the 2022 notebook).
    names = [n.replace(" ", "").strip() for n in value.split(",")]
    return sorted({n for n in names if n})


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.rename(columns=COLUMNS).copy()
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["year"] = df["datetime"].dt.year
    df["cast_truncated"] = df["cast"].fillna("").str.endswith(TRUNCATION_MARK.strip())
    df["cast_list"] = df["cast"].map(_split_names)
    df["crew_list"] = df["crew"].map(_split_names)
    df["cast_size"] = df["cast_list"].str.len()
    return df


def transactions(df: pd.DataFrame, year: int, people: str = "cast") -> list[list[str]]:
    """One transaction per show: its cast (people="cast") or cast + crew ("cast_crew").

    A show that runs across two half-year files is counted once per year.
    """
    sub = df[df["year"] == year].drop_duplicates("show_code")
    if people == "cast":
        baskets = sub["cast_list"]
    elif people == "cast_crew":
        baskets = sub["cast_list"] + sub["crew_list"]
    else:
        raise ValueError("people must be 'cast' or 'cast_crew'")
    return [sorted(set(b)) for b in baskets if len(set(b)) > 1]


def pair_counts(baskets: list[list[str]]) -> pd.DataFrame:
    """How many shows each pair of people appeared in together."""
    counts = Counter()
    for basket in baskets:
        counts.update(combinations(basket, 2))
    out = pd.DataFrame([(a, b, n) for (a, b), n in counts.items()], columns=["a", "b", "shows"])
    return out.sort_values("shows", ascending=False, ignore_index=True)
