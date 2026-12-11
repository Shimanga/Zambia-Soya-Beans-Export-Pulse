"""Export price premium, exchange rate effect, export value decomposition, competitors, production context."""
import pandas as pd
import matplotlib.pyplot as plt
from common import sheet, load_trade, fra_series, fx_series, save_table, save_fig

trade = load_trade()
fra = fra_series()
fx = fx_series()
FLAT_FX = 23.0

# 1. Zambia premium over FRA, flat rate vs year-specific rate
z = trade[trade["Reporter"] == "Zambia"].set_index("Year")
rows = []
for y in (2021, 2022):
    usd = z.loc[y, "usd_per_kg"]
    for label, rate in (("flat K23", FLAT_FX), ("year-specific", fx[y])):
        zmw = usd * rate
        rows.append({"year": y, "fx_basis": label, "zmw_per_usd": round(rate, 2),
                     "export_usd_per_kg": round(usd, 4), "export_zmw_per_kg": round(zmw, 2),
                     "fra_zmw_per_kg": fra[y], "premium_zmw_per_kg": round(zmw - fra[y], 2),
                     "premium_pct": round((zmw / fra[y] - 1) * 100, 1)})
prem = pd.DataFrame(rows)
save_table(prem, "premium_by_fx")
print(prem.to_string(index=False))

# 2. Decomposition of change in Zambia export value, 2021 to 2022 (USD)
v0, v1 = z.loc[2021, "Trade Value 1000USD"] * 1000, z.loc[2022, "Trade Value 1000USD"] * 1000
q0, q1 = z.loc[2021, "Quantity"], z.loc[2022, "Quantity"]
p0, p1 = z.loc[2021, "usd_per_kg"], z.loc[2022, "usd_per_kg"]
qty_effect = (q1 - q0) * p0
price_effect = (p1 - p0) * q1
dec = pd.DataFrame({"component": ["Quantity effect", "Price effect", "Total change"],
                    "usd_million": [qty_effect / 1e6, price_effect / 1e6, (v1 - v0) / 1e6]}).round(2)
save_table(dec, "export_value_change")
print("\n", dec.to_string(index=False))
assert abs(qty_effect + price_effect - (v1 - v0)) < 1

# 3. Quantity change by exporter
piv = trade.pivot(index="Reporter", columns="Year", values="Quantity") / 1e6
piv["change_pct"] = (piv[2022] / piv[2021] - 1) * 100
save_table(piv.round(1).rename(columns={2021: "kt_2021", 2022: "kt_2022"}).reset_index(), "export_tonnes_by_exporter")
print("\n", piv.round(1).to_string())

# 4. Production context
prod = sheet("production")
prov = prod.groupby("Province")[["Production (MT)", "Sales (MT)"]].sum().sort_values("Production (MT)", ascending=False)
prov["share_pct"] = (prov["Production (MT)"] / prov["Production (MT)"].sum() * 100).round(1)
save_table(prov.reset_index(), "production_by_province")
tot = prod["Production (MT)"].sum()
ctx = pd.DataFrame({"year": [2021, 2022], "export_kt": [q0 / 1e6, q1 / 1e6]})
ctx["export_share_of_one_season_production_pct"] = (ctx["export_kt"] * 1000 / tot * 100).round(1)
save_table(ctx, "export_share_of_production")
print("\n", prov.to_string(), "\n", ctx.to_string(index=False))

# Figures
fig, ax = plt.subplots(figsize=(7, 4))
w = 0.35
x = range(2)
ax.bar([i - w / 2 for i in x], [prem[(prem.year == y) & (prem.fx_basis == "flat K23")].premium_pct.iloc[0] for y in (2021, 2022)], w, label="Flat K23 per USD")
ax.bar([i + w / 2 for i in x], [prem[(prem.year == y) & (prem.fx_basis == "year-specific")].premium_pct.iloc[0] for y in (2021, 2022)], w, label="Year-specific rate")
ax.set_xticks(list(x)); ax.set_xticklabels(["2021", "2022"])
ax.set_ylabel("Export unit value above FRA price (%)")
ax.set_title("Zambia soya export premium depends on the exchange rate used")
ax.legend(); ax.axhline(0, color="black", lw=0.8)
plt.tight_layout(); save_fig("fig1_premium_flat_vs_year_fx.png"); plt.close()

fig, ax = plt.subplots(figsize=(7, 4))
comp = trade[~((trade.Reporter == "Malawi") & (trade.Year == 2021))].pivot(index="Reporter", columns="Year", values="usd_per_kg")
comp.plot.bar(ax=ax, rot=0)
ax.set_ylabel("Export unit value (USD per kg)")
ax.set_title("Regional export unit values (Malawi 2021 excluded as outlier)")
plt.tight_layout(); save_fig("fig2_competitor_unit_values_usd.png"); plt.close()

fig, ax = plt.subplots(figsize=(7, 4))
prov["Production (MT)"].plot.bar(ax=ax, rot=45)
ax.set_ylabel("Production (MT), one season")
ax.set_title("Soya bean production by province")
plt.tight_layout(); save_fig("fig3_production_by_province.png"); plt.close()

# Export price by destination at the year-specific rate, against the FRA depot price
dest = sheet("destination_prices")
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, y in zip(axes, (2021, 2022)):
    d = dest[dest["year"] == y].copy()
    d["zmw"] = d["export_price_usd_per_kg"] * fx[y]
    d = d.sort_values("zmw", ascending=False)
    ax.bar(d["destination"], d["zmw"], color="tab:blue")
    ax.axhline(fra[y], color="red", ls="--", lw=1.2, label=f"FRA depot price K{fra[y]:.0f}")
    for i, v in enumerate(d["zmw"]):
        ax.text(i, v + 0.2, f"{v:.2f}", ha="center", fontsize=8)
    ax.set_title(f"{y} at K{fx[y]:.2f} per USD", fontsize=10)
    ax.legend(fontsize=8, loc="upper right")
axes[0].set_ylabel("Export unit value (K per kg)")
fig.suptitle("Zambia soya bean export unit value by destination against the FRA depot price", fontsize=10)
plt.tight_layout(); save_fig("fig8_export_price_by_destination.png"); plt.close()
