"""Data quality checks. Run first. Prints every issue found and writes them to the data_checks sheet of outputs/results.xlsx"""
import pandas as pd
from common import sheet, load_trade, reset_results, save_table

lines = []


def log(msg):
    print(msg)
    lines.append(msg)


reset_results()

trade = load_trade()
log("CHECK 1. Unit value outliers in competitor export data (USD/kg)")
med = trade["usd_per_kg"].median()
for _, r in trade.iterrows():
    ratio = r["usd_per_kg"] / med
    if ratio > 2 or ratio < 0.4:
        log(f"  FLAG {r['Reporter']} {r['Year']}: {r['usd_per_kg']:.2f} USD/kg is {ratio:.1f}x the sample median ({med:.2f})")
log("  Malawi 2021 is far above every other observation and above its own 2022 value. Treat as a likely data error or re-export artefact and exclude it from competitor comparisons.")
log("  Mozambique is low in both years (0.34 and 0.24), so it looks like a genuine low-price exporter and is kept.")

prod = sheet("production")

log("\nCHECK 2. District names that appear under more than one province")
dup = prod[prod.duplicated("District", keep=False)][["Province", "District", "Production (MT)"]]
log(dup.to_string(index=False))
log("  Ndola belongs to Copperbelt and Mpongwe to Copperbelt. The Central/Ndola and Northern/Mpongwe rows look mislabelled. Combined they are 2,979 MT, under 1 percent of production, so province shares barely move.")

log("\nCHECK 3. Spelling")
bad = prod[prod["District"].str.contains(r"\d")]["District"].tolist()
log(f"  District names containing digits: {bad} (Itezhi-tezhi)")

log("\nCHECK 4. Yield column against production / hectares harvested")
y = prod["Production (MT)"] / prod["Hectares Harvested"]
d = (y - prod["Yield (MT/ Ha)"]).abs()
log(f"  max abs difference = {d.max():.3f} t/ha, mean = {d.mean():.3f}")

log("\nCHECK 5. Production data has no year column")
log("  The data is labelled 2021-2022 but gives one season only. State which season in the README before comparing with calendar year exports.")

log("\nCHECK 6. FRA prices")
log("  The 2020 value of K3/kg is less than a third of 2021. Verify it. A step from 3 to 10 may be a data error or a change in what FRA bought.")

save_table(pd.DataFrame({"check": "\n".join(lines).split("\n")}), "data_checks")
