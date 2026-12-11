"""Netback decision model with route based costs.

Decision: sell a kilogram locally at the FRA price, or export it.
Cost to export (ZMW/kg) = transport rate (ZMW per tonne-km) / 1000 x haul distance (km) + export-specific handling (ZMW/kg)
Export-specific handling is not established in the sources and is set to zero. It is a parameter in the assumptions file.
USD rates are converted to ZMW at the annual exchange rate of the year being modelled.
Netback from export (ZMW/kg) = export price (USD/kg) x exchange rate (ZMW/USD) - cost to export
Export is preferred when netback exceeds the FRA price net of the cost of delivering to the FRA depot.
FRA net price (ZMW/kg) = FRA price - FRA delivery rate (ZMW per tonne-km) / 1000 x depot distance (km).

Rates, distances and prices come from the sheets of data/soya_export_data.xlsx (transport_rates, routes, fra_delivery, prices_fx).
All are editable. Sea freight and border fees are not included.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from common import sheet, load_trade, fra_series, fx_series, save_table, save_fig

fra = fra_series()
fx = fx_series()
dest = sheet("destination_prices")
assump = sheet("transport_rates").set_index(["scenario", "year"])
SCENARIOS = list(dict.fromkeys(assump.index.get_level_values("scenario")))
routes = sheet("routes").set_index("destination")
fd = sheet("fra_delivery").set_index("parameter")["value"]
FRA_DELIVERY_COST = fd["fra_delivery_rate_zmw_per_tonne_km"] / 1000 * fd["fra_delivery_km"]
fra_net = fra - FRA_DELIVERY_COST  # FRA price net of the cost of delivering to the depot
trade = load_trade()
z = trade[trade["Reporter"] == "Zambia"].set_index("Year")["usd_per_kg"]

def rate_in_zmw(scenario, year):
    """Transport rate in ZMW per tonne-km for a scenario and year."""
    v = assump.loc[(scenario, year), "transport_rate"]
    return v * fx[year] if assump.loc[(scenario, year), "rate_currency"].startswith("USD") else v

rows = []
for _, r in dest.iterrows():
    y = int(r["year"])
    d = routes.loc[r["destination"], "road_km"]
    gross = r["export_price_usd_per_kg"] * fx[y]
    row = {"year": y, "destination": r["destination"], "road_km": d, "export_usd_per_kg": round(r["export_price_usd_per_kg"], 3),
           "fx": fx[y], "gross_zmw_per_kg": round(gross, 2), "fra_zmw_per_kg": fra[y], "fra_net_of_delivery_zmw_per_kg": round(fra_net[y], 2)}
    for s in SCENARIOS:
        rate_zmw = rate_in_zmw(s, y)
        h = assump.loc[(s, y), "export_handling_zmw_per_kg"]
        cost = rate_zmw / 1000 * d + h
        row[f"cost_{s}"] = round(cost, 2)
        row[f"netback_vs_fra_{s}"] = round(gross - cost - fra_net[y], 2)
        row[f"breakeven_haul_km_{s}"] = round(max(gross - fra_net[y] - h, 0) / (rate_zmw / 1000))
    rows.append(row)
nb = pd.DataFrame(rows).sort_values(["year", "netback_vs_fra_igc_reference"], ascending=[True, False])
save_table(nb, "netback_by_destination")
print(nb.to_string(index=False))

# Heatmap using the weighted average export unit value, cost axis wide enough to cover the route costs
fx_grid = np.arange(15, 24.5, 0.5)
cost_grid = np.arange(0, 9.25, 0.25)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
for ax, y in zip(axes, (2021, 2022)):
    usd = z[y]
    adv = np.array([[usd * f - c - fra_net[y] for f in fx_grid] for c in cost_grid])
    im = ax.imshow(adv, origin="lower", aspect="auto", cmap="RdYlGn", vmin=-8, vmax=8,
                   extent=[fx_grid[0] - 0.25, fx_grid[-1] + 0.25, cost_grid[0] - 0.125, cost_grid[-1] + 0.125])
    ax.contour(fx_grid, cost_grid, adv, levels=[0], colors="black", linewidths=1.5)
    ax.axvline(fx[y], color="blue", ls="--", lw=1)
    for i, (dname, rr) in enumerate(routes.iterrows()):
        c = rate_in_zmw("igc_reference", y) / 1000 * rr["road_km"] + assump.loc[("igc_reference", y), "export_handling_zmw_per_kg"]
        ax.axhline(c, color="black", ls=":", lw=0.8)
        ax.text(15.1 + 2.3 * i, c + 0.12, dname, fontsize=7)
    ax.set_title(f"{y}: export advantage over net FRA price (ZMW/kg)\nweighted average export unit value", fontsize=10)
    ax.set_xlabel("Exchange rate (ZMW per USD)")
axes[0].set_ylabel("Cost to export (ZMW per kg)")
fig.text(0.5, -0.02, "Dotted lines show each route's cost at the IGC reference rate. Blue dashed line is the actual annual exchange rate.", ha="center", fontsize=8)
fig.colorbar(im, ax=axes, label="ZMW/kg, green = export wins")
save_fig("fig4_sensitivity_heatmap.png", bbox_inches="tight")
plt.close()

# Break-even haul distance by destination for the three scenarios
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
labels = {"igc_reference": "IGC reference (USD 0.04 in 2021, 0.0567 in 2022)", "igc_high": "IGC high (USD 0.06 per tonne-km)", "unido_smallholder": "FAO/UNIDO smallholder (K4 per tonne-km)"}
colors = {"igc_reference": "tab:green", "igc_high": "tab:orange", "unido_smallholder": "lightgrey"}
for ax, y in zip(axes, (2021, 2022)):
    d = nb[nb.year == y].sort_values("road_km")
    xs = np.arange(len(d))
    for k, sc in enumerate(labels):
        ax.bar(xs + (k - 1) * 0.27, d[f"breakeven_haul_km_{sc}"], 0.27, label=labels[sc], color=colors[sc])
    ax.scatter(xs, d["road_km"], color="red", zorder=3, label="actual haul from Lusaka")
    ax.set_xticks(xs); ax.set_xticklabels(d["destination"], fontsize=8)
    ax.set_title(f"{y}: farthest haul at which export beats net FRA (km)", fontsize=10)
axes[0].legend(fontsize=6.5)
plt.tight_layout(); save_fig("fig5_breakeven_cost_by_destination.png"); plt.close()
