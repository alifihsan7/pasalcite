"""M1: pull a tax subset of ID_REG_Parsed without downloading the full 1.6 GB dataset."""

import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
HF_PARQUET = "hf://datasets/Azzindani/ID_REG_Parsed/*.parquet"


def build_catalog(out: Path = RAW / "catalog.parquet") -> Path:
    """One row per regulation. Reads only the metadata columns, never Content."""
    out.parent.mkdir(parents=True, exist_ok=True)
    duckdb.sql(
        f"""
        COPY (
            SELECT "Regulation Name" AS name, "Regulation Number" AS number, "Year" AS year,
                   "About" AS about, count(*) AS n_rows, count(DISTINCT "Article") AS n_articles
            FROM '{HF_PARQUET}'
            GROUP BY ALL
        ) TO '{out.as_posix()}' (FORMAT parquet)
        """
    )
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["catalog"]:
        print(build_catalog())
    else:
        sys.exit("usage: python -m pasalcite.data catalog")
