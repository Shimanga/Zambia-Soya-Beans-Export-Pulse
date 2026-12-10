"""Long run context from FAOSTAT trade data for Zambia, 1961 to 2024.

Questions answered
1. How typical were 2021 and 2022 for soya bean exports.
2. How large are bean exports next to soya cake and oil exports.
3. Do FAOSTAT 2021 and 2022 figures agree with the trade sheet used in the other scripts.
"""
import pandas as pd
import matplotlib.pyplot as plt
from common import sheet, load_trade, save_table, save_fig

wide = sheet("fao_soya_exports")
wide["usd_per_kg"] = (wide["export_value_1000usd"] / wide["export_tonnes"]).where(wide["export_tonnes"] > 0)

beans = wide[wide["Item"] == "Soya beans"].set_index("Year")
cake = wide[wide["Item"] == "Cake of soya beans"].set_index("Year")

# 1. Typicality of 2021 and 2022
recent = beans.loc[2010:2024, "export_tonnes"]
stats = pd.DataFrame({
    "metric": ["Mean annual export tonnes 2010 to 2024", "Median annual export tonnes 2010 to 2024",
               "Coefficient of variation 2010 to 2024", "Largest year", "Smallest year",
               "2021 tonnes", "2022 tonnes", "2023 tonnes", "2024 tonnes"],
    "value": [recent.mean(), recent.median(), recent.std() / recent.mean(),
              f"{recent.idxmax()} ({recent.max():,.0f})", f"{recent.idxmin()} ({recent.min():,.0f})",
              beans.loc[2021, "export_tonnes"], beans.loc[2022, "export_tonnes"],
              beans.loc[2023, "export_tonnes"], beans.loc[2024, "export_tonnes"]]})
stats["value"] = stats["value"].apply(lambda v: round(v, 2) if isinstance(v, float) else v)
save_table(stats, "bean_export_variability")
print(stats.to_string(index=False))

# 2. Beans next to cake
cmp_ = pd.DataFrame({"beans_value_1000usd": beans["export_value_1000usd"], "cake_value_1000usd": cake["export_value_1000usd"]}).loc[2010:2024]
cmp_["cake_to_beans_value_ratio"] = (cmp_["cake_value_1000usd"] / cmp_["beans_value_1000usd"]).round(1)
save_table(cmp_.reset_index(), "beans_vs_cake_value")
print("\n", cmp_.to_string())

# 3. Reconcile with trade sheet
trade = load_trade()
z = trade[trade["Reporter"] == "Zambia"].set_index("Year")
rec = pd.DataFrame({"year": [2021, 2022],
                    "faostat_tonnes": [beans.loc[y, "export_tonnes"] for y in (2021, 2022)],
                    "trade_sheet_tonnes": [z.loc[y, "Quantity"] / 1000 for y in (2021, 2022)],
                    "faostat_value_1000usd": [beans.loc[y, "export_value_1000usd"] for y in (2021, 2022)],
                    "trade_sheet_value_1000usd": [z.loc[y, "Trade Value 1000USD"] for y in (2021, 2022)]})
rec["value_gap_pct"] = ((rec["faostat_value_1000usd"] / rec["trade_sheet_value_1000usd"] - 1) * 100).round(1)
save_table(rec, "faostat_check")
print("\n", rec.to_string(index=False))

# Figures
b = beans.loc[2000:2024]
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(b.index, b["export_tonnes"] / 1000, color="lightgrey")
for y in (2021, 2022):
    ax.bar(y, b.loc[y, "export_tonnes"] / 1000, color="tab:blue")
ax.set_ylabel("Soya bean exports (thousand tonnes)")
ax.set_title("Zambia soya bean exports swing widely. The study years (blue) were not extremes")
ax.title.set_fontsize(10)
plt.tight_layout(); save_fig("fig6_long_run_bean_exports.png"); plt.close()

c = cmp_.loc[2013:2024]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(c.index, c["beans_value_1000usd"] / 1000, marker="o", label="Soya beans")
ax.plot(c.index, c["cake_value_1000usd"] / 1000, marker="o", label="Soya cake")
ax.set_ylabel("Export value (USD million)")
ax.set_title("Soya cake earns several times more export value than raw beans", fontsize=10)
ax.legend()
plt.tight_layout(); save_fig("fig7_beans_vs_cake_value.png"); plt.close()
