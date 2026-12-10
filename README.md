# Zambia Soya Bean Exports 2021 to 2022

**A decision-support model for a Lusaka-based farmer group choosing between selling at the FRA price and exporting.**

Export price tables make exporting look easy to justify. This project asks what is left for the farmer after the exchange rate is applied correctly and the cost of hauling beans to the border is taken out. At year-specific exchange rates the export advantage in 2022 almost disappears. Once haulage is priced by distance, the result depends heavily on which transport rate applies.

## What the analysis found

**1. The exchange rate assumption changes the answer.**
Zambia's export unit value was 48 percent above the FRA depot price in 2021 and 41 percent above in 2022 when converted at a flat K23 per USD. At the average rate for each year (K20.02 and K16.94) the premium is 29 percent and 4 percent.

![Premium by exchange rate treatment](Images/fig1_premium_flat_vs_year_fx.png)

**2. Transport costs decide whether the export premium survives.**
The comparison is made at the group's store. Cost to export is the transport rate multiplied by the haul distance from Lusaka. The FRA price is a depot price, so the cost of delivering to the depot is deducted from it first (K4 per tonne-km over an assumed 100 km, or K0.40 per kg). Three transport rates are tested. The two transport-cost benchmarks come from Nsomba and Roberts (IGC, 2023) and are converted at each year's exchange rate. The IGC reference rate is US$0.04 per tonne-km in 2021. For 2022 it is US$0.0567, a time-weighted rate that reflects the report's increase to US$0.06 from March 2022 (two months at US$0.04 and ten at US$0.06). The IGC high rate of US$0.06 is the stress test. For 2021 it is hypothetical because the report applies it only from March 2022. The third rate is K4 per tonne-km from the FAO/UNIDO (2025) soya bean value chain report. That is a smallholder transport benchmark and not a commercial export freight rate, so it works as a high-cost comparison.

At the IGC reference rate, exporting beat the net FRA price in 2021 for India (by K4.23 per kg), South Africa (K1.92) and Tanzania (K1.84). In 2022 only Tanzania did (K1.61). South Africa narrowly failed, short by K0.19. At the IGC high rate the picture is the same with slightly smaller margins. At the K4 smallholder rate exporting loses everywhere in both years. Zimbabwe never wins because its export price is below the FRA price before any cost is counted.

The farthest haul at which exporting still beats FRA shows how much room each route has. In 2022 it is about 2,780 km for Tanzania against an actual haul of 1,100 km. For South Africa it is about 1,550 km against 1,750 km, so that route narrowly fails.

![Farthest haul at which export beats FRA](Images/fig5_breakeven_cost_by_destination.png)

The heatmap shows the wider picture for the weighted average export price. The dotted lines mark the route cost of each destination at the IGC reference rate. The blue dashed line marks the actual annual average exchange rate for that year.

![Sensitivity heatmap](Images/fig4_sensitivity_heatmap.png)

**3. The best destination changes from year to year.**
India had the highest export price in 2021 and one of the lowest in 2022. Tanzania was the only destination that stayed competitive against the FRA price in both years under both IGC scenarios. India's 2021 result excludes sea freight and would shrink once it is added.

**4. The drop in export value came from lost tonnes.**
Exports fell from USD 21.5 million to USD 12.3 million. The quantity effect was minus USD 9.8 million and the price effect was plus USD 0.6 million. Zambia's tonnes fell 46 percent while South Africa's rose 503 percent. The IGC report describes a soybean export ban in 2021 that took effect around September and was partly relaxed in October. The FAO/UNIDO report separately notes a 2021 export ban on soya meal, and a 2022 situation where farmers expecting to export to China were left uncertain and FRA stepped in at K11 per kg. Policy shaped both years.

**5. Two years is a thin window.**
FAOSTAT data from 1961 to 2024 shows annual bean exports swinging between 1,200 and 92,000 tonnes since 2010, with a coefficient of variation of 1.23. 2023 exports were five times 2022. Conclusions about 2021 and 2022 should not be read as a trend.

![Long run bean exports](Images/fig6_long_run_bean_exports.png)

**6. Most of the export money is in cake.**
Soya cake earned 4.0 times the value of raw beans in 2021 and 6.8 times in 2022. A bean sold to a local crusher may therefore reach the export market anyway. The same report gives processor prices of K8 to K15 per kg depending on the quantity delivered, so FRA is only one of the local options.

![Beans and cake export value](Images/fig7_beans_vs_cake_value.png)

**7. Exports are a small outlet.**
Bean exports equal roughly 4 to 8 percent of one season of national production. Central and Eastern provinces produce 69 percent of the crop.

## Visual summaries

Figures marked "generated" are produced by the scripts and saved in `Images/`. Figures marked "original" are the images from the first version of this repository. Keep them in the `Images/` folder so these links keep working.

| Figure | Description |
|---|---|
| ![Premium by exchange rate](Images/fig1_premium_flat_vs_year_fx.png) | **Figure 1 (generated).** Export unit value above the FRA price in 2021 and 2022, using a flat K23 per USD and the average rate for each year. |
| ![Competitor unit values](Images/fig2_competitor_unit_values_usd.png) | **Figure 2 (generated).** Export unit values in USD per kg for Zambia, South Africa, Tanzania, Malawi and Mozambique. Malawi 2021 is excluded as an outlier. |
| ![Production by province](Images/fig3_production_by_province.png) | **Figure 3 (generated).** Soya bean production by province for one season. Central and Eastern provinces produce 69 percent. |
| ![Sensitivity heatmap](Images/fig4_sensitivity_heatmap.png) | **Figure 4 (generated).** Export advantage over the net FRA price across exchange rates and costs, with the route cost of each destination at the IGC reference rate marked by dotted lines and the actual annual average exchange rate marked by a blue dashed line. |
| ![Break-even haul](Images/fig5_breakeven_cost_by_destination.png) | **Figure 5 (generated).** Farthest haul from Lusaka at which exporting still beats the net FRA price, under the two IGC transport-cost benchmarks and the FAO/UNIDO smallholder rate. |
| ![Long run exports](Images/fig6_long_run_bean_exports.png) | **Figure 6 (generated).** Zambia soya bean exports in thousand tonnes since 2000. The study years are highlighted. |
| ![Beans and cake](Images/fig7_beans_vs_cake_value.png) | **Figure 7 (generated).** Export value of soya beans and soya cake since 2013. |
| ![Production data](Images/production_data.png) | **Figure 8 (original).** Provincial production concentration from the first version. |
| ![Export trend analysis](Images/Export_data.png) | **Figure 9 (original).** Export unit prices in USD per kg by destination, 2021 to 2022. Blank means no exports. |
| ![Local price analysis](Images/Local_price_analysis_per_kg.png) | **Figure 10 (original).** Local FRA prices in ZMW per kg. |
| ![Competitor price analysis](Images/Competitor_analysis.png) | **Figure 11 (original).** Zambia against regional export competitors. |

**Interactive dashboard.** [Tableau Public, export unit prices and quantities by destination](https://public.tableau.com/app/profile/shimanga.mubitana/viz/Book1_17648309333440/Dashboard1)

<!-- To add a new image, save it in Images/ and add a row to the table above using the same pattern. Write the description in one or two sentences. -->

## Decision rule

Cost to export (ZMW per kg) = transport rate (ZMW per tonne-km) divided by 1,000, multiplied by haul distance (km). USD rates are converted at the exchange rate of the year being modelled.

Netback from export (ZMW per kg) = export price (USD per kg) x exchange rate (ZMW per USD) minus cost to export.

Net FRA price (ZMW per kg) = FRA price minus the cost of delivering to the depot. The delivery cost is the FAO/UNIDO smallholder rate of K4 per tonne-km, divided by 1,000 and multiplied by an assumed depot distance of 100 km. The 4 is a sourced rate. The 100 km is derived from the FAO/UNIDO farm budgets and should be replaced with the real distance. This gives a delivery cost of K0.40 per kg and net FRA prices of K9.60 per kg in 2021 (K10 less K0.40) and K10.60 per kg in 2022 (K11 less K0.40).

Export-specific handling costs are not established in the sources, so they are set to zero. The assumptions file has a parameter for them. Handling that a farmer group incurs under both options cancels out of the comparison.

Export is preferred when netback exceeds the net FRA price. The break-even haul distance is the farthest distance at which that still holds.

## How to run

```
pip install -r requirements.txt
python src/01_data_checks.py
python src/02_export_trends.py
python src/03_netback_model.py
python src/04_long_run_context.py
```

The figures are saved in `Images/` and every result table is written to `outputs/results.xlsx`, one sheet per table. All inputs sit in one workbook, `data/soya_export_data.xlsx`. The sheets `prices_fx`, `destination_prices`, `routes`, `transport_rates` and `fra_delivery` hold the assumptions and can be edited. The `sources` sheet records where each sheet comes from and what still needs checking.

## Repository layout

```
data/              soya_export_data.xlsx, all inputs and sources in one workbook
src/               four scripts run in order, plus a small helper file
Images/            the seven generated figures and the original images
outputs/           results.xlsx with every result table
```

## Data quality

`src/01_data_checks.py` writes its findings to the `data_checks` sheet of `outputs/results.xlsx`. Issues found include a Malawi 2021 unit value of USD 2.36 per kg (three times the sample median, excluded from competitor charts), two mislabelled district rows in the production file and a district name typo. The FRA price for 2020 is under a third of the 2021 price and still needs checking. The 2022 price of K11 is confirmed by the FAO/UNIDO report. Nsomba and Roberts report Zambian soybean exports at about US$600 per tonne in 2021, close to the USD 0.64 per kg unit value used here. FAOSTAT and the trade sheet agree on 2021 and 2022 tonnes. Their export values differ by 1.2 percent and 0.2 percent.

## Limitations

- The IGC rates are regional freight benchmarks, not quotations for specific Zambian export routes. The US$0.06 rate applies from March 2022 in the source, and its use for 2021 is a hypothetical stress test. The IGC report describes the US$0.04 to 0.06 range as including border costs. The FAO/UNIDO K4 rate represents smallholder transport and is included as a high-cost comparison.
- Route distances are approximate road distances from Lusaka and need checking. The India haul uses the 1,950 km Lusaka to Dar es Salaam distance given by Nsomba and Roberts (2023). Sea freight to India, export documentation, drying, cleaning and aggregator margins are not included.
- The FRA depot distance of 100 km is derived from the haul implied by the FAO/UNIDO farm budgets. It is not a stated distance. A group more than about 150 km from a depot would see South Africa in 2022 move into positive territory.
- Export-specific handling costs are set to zero because no source establishes them. This favours exporting slightly, so the margins reported for exporting are upper bounds.
- The model uses national export unit values as destination prices. A farmer group may receive different prices depending on quality, quantity, contracts and market access.
- The model describes a farmer group based in Lusaka. Groups in other provinces face different haul distances.
- A single FRA price hides large swings in the local alternative. Nsomba and Roberts report Lusaka soybean prices rising from about US$350 per tonne in May 2021 to US$780 in August 2021, with a soybean export ban in place from around September. Processor and market prices are therefore a necessary second benchmark.
- The production file covers one unstated season, so the export share of production is approximate.
- Destination quantities are not in the repository, so concentration measures and an allocation model are not built yet.

## Next steps

- Verify route distances and obtain commercial freight quotations for selected destinations.
- Add processor prices as a second local option and rerun the decision rule.
- Add destination quantities and build an allocation model that maximises total net returns subject to market capacity limits.
- Use monthly exchange rates and extend the years covered.
- Add uncertainty in export prices, transport costs and exchange rates.

*Analysis by Shimanga Mubitana. Transport-cost benchmarks are from Nsomba and Roberts (2023), Building Competitive Agricultural Markets for Zambia, Unlocking Export Potential (IGC and CCRED). The smallholder transport benchmark is from FAO and UNIDO (2025), The Soya Bean Value Chain in Zambia, Analysis and Strategy Design 2024 to 2033. Exchange rates are annual averages from Penn World Table 11.0. A farmer facing summary of the first version is in the Agriculture in Zambia article on Zambia's soya bean export pulse.*
