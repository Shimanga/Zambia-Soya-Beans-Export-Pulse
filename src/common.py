"""Shared paths and helpers. All inputs come from data/soya_export_data.xlsx and all tables go to outputs/results.xlsx."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "soya_export_data.xlsx"
OUT = ROOT / "outputs"
RESULTS = OUT / "results.xlsx"
OUT.mkdir(exist_ok=True)


def sheet(name):
    return pd.read_excel(DATA, sheet_name=name)


def load_trade():
    t = sheet("export_trade")
    t["usd_per_kg"] = t["Trade Value 1000USD"] * 1000 / t["Quantity"]
    return t


def fra_series():
    return sheet("prices_fx").set_index("year")["fra_price_zmw_per_kg"]


def fx_series():
    return sheet("prices_fx").set_index("year")["zmw_per_usd"]


def reset_results():
    if RESULTS.exists():
        RESULTS.unlink()


def save_table(df, name):
    """Write a table to its own sheet in outputs/results.xlsx."""
    if RESULTS.exists():
        writer = pd.ExcelWriter(RESULTS, engine="openpyxl", mode="a", if_sheet_exists="replace")
    else:
        writer = pd.ExcelWriter(RESULTS, engine="openpyxl")
    with writer as w:
        df.to_excel(w, sheet_name=name, index=False)
    wb = load_workbook(RESULTS)
    ws = wb[name]
    for c in ws[1]:
        c.font = Font(bold=True)
    for col in ws.columns:
        width = max(len(str(c.value)) if c.value is not None else 0 for c in col[:60])
        ws.column_dimensions[col[0].column_letter].width = min(max(10, width + 2), 60)
    wb.properties.creator = ""
    wb.properties.lastModifiedBy = ""
    wb.save(RESULTS)


def save_fig(name, **kwargs):
    """Save a figure without software metadata."""
    plt.savefig(OUT / name, dpi=160, metadata={"Software": None}, **kwargs)
