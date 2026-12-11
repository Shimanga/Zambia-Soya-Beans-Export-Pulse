# Zambia Soya Bean Exports 2021 to 2022

**A decision-support model for a Lusaka-based farmer group choosing between selling at the FRA price and exporting.**

This project studies Zambia's soya bean export market in 2021 and 2022. It asks what a farmer group is left with once the exchange rate is applied correctly and the cost of hauling beans to the border is taken out. The analysis has two parts. The market overview describes where soya beans are grown, who buys them, the export unit values by destination and how Zambia compares with other exporters. The decision model then turns those prices into a netback for each destination and compares it with the price paid by the Food Reserve Agency (FRA).

## Key findings

- At each year's average exchange rate, Zambia's export unit value was 29 percent above the gross FRA depot price in 2021 and 4 percent above it in 2022.
- After the cost of hauling from Lusaka, exporting beat the net FRA price in 2021 for India, South Africa and Tanzania. In 2022 only Tanzania did, and South Africa fell short by K0.19 per kg.
- At the higher smallholder transport rate, exporting loses to the net FRA price at every destination in both years.
- The destination with the highest export unit value changed between years, and Zimbabwe's was below the FRA depot price in both.
- Zambia's export earnings fell from USD 21.5 million to USD 12.3 million because fewer tonnes were sold. Export policy shaped both years.
- Two years is a thin window. Soya cake earns four to seven times the export value of raw beans, so a bean sold to a local processor may still reach the export market.

## Market overview

### Where soya beans are grown

Central and Eastern provinces grow 69 percent of the crop, with Central at 41 percent and Eastern at 28 percent. Copperbelt follows with 13 percent. The production data covers one unstated season. Bean exports equal roughly 4 to 8 percent of that season's production, so exporting is a small outlet for the national crop.

![Soya bean production by province](Images/fig3_production_by_province.png)

### Destination export unit values

Export unit values differ widely by destination and change from year to year. India recorded the highest export unit value in 2021 and one of the lowest in 2022. Tanzania recorded the highest in 2022. Zimbabwe's export unit value was below the FRA depot price in both years. The chart converts each dollar value at the average exchange rate for the year. These are national export unit values, so they indicate market levels and do not establish what a particular farmer group would receive.

![Export unit value by destination against the FRA depot price](Images/fig8_export_price_by_destination.png)

An interactive view of export unit values and quantities by destination is on [Tableau Public](https://public.tableau.com/app/profile/shimanga.mubitana/viz/Book1_17648309333440/Dashboard1).

### The local alternative

The FRA price was K10 per kg in 2021 and K11 per kg in 2022. A single FRA price hides large swings in the local market. Nsomba and Roberts (2023) report Lusaka soybean prices rising from about US$350 per tonne in May 2021 to US$780 in August 2021. The FAO/UNIDO (2025) report gives processor prices of K8 to K15 per kg depending on the quantity delivered. FRA is therefore one local option among several.

### How Zambia compares with other exporters

Zambia's export unit values were slightly lower than those of Tanzania and South Africa in both years and well above those of Mozambique. The comparison is in US dollars to avoid exchange rate effects. Malawi 2021 (USD 2.36 per kg, three times the sample median) looks like a data error and is excluded.

![Export unit values by exporter](Images/fig2_competitor_unit_values_usd.png)

### Export quantities over time

Exports fell from USD 21.5 million in 2021 to USD 12.3 million in 2022. The quantity effect was minus USD 9.8 million and the price effect was plus USD 0.6 million. Zambia's tonnes fell 46 percent while South Africa's rose 503 percent. The IGC report describes a soybean export ban in 2021 that took effect around September and was partly relaxed in October. The FAO/UNIDO report separately notes a 2021 export ban on soya meal, and a 2022 situation where farmers expecting to export to China were left uncertain and FRA stepped in at K11 per kg.

FAOSTAT data from 1961 to 2024 shows annual bean exports swinging between 1,200 and 92,000 tonnes since 2010, with a coefficient of variation of 1.23. Exports in 2023 were five times those of 2022. Conclusions about 2021 and 2022 should not be read as a trend.

![Long-run bean exports](Images/fig6_long_run_bean_exports.png)

Soya cake earned 4.0 times the value of raw beans in 2021 and 6.8 times in 2022.

![Beans and cake export value](Images/fig7_beans_vs_cake_value.png)

## Decision model

### The exchange rate matters

Converting every price at a single fixed rate of K23 per USD puts Zambia's export unit value 48 percent above the gross FRA depot price in 2021 and 41 percent above in 2022. At the average rate for each year (K20.02 and K16.94) the premium is 29 percent and 4 percent. Because the kwacha was stronger in 2022, each dollar earned fewer kwacha.

![Premium by exchange rate treatment](Images/fig1_premium_flat_vs_year_fx.png)

### Transport costs decide whether the premium survives

The comparison is made at the group's store. Cost to export is the transport rate multiplied by the haul distance from Lusaka. The FRA price is a depot price, so the cost of delivering to the depot is deducted first (K4 per tonne-km over an assumed 100 km, or K0.40 per kg).

Three transport rates are tested. The two transport-cost benchmarks come from Nsomba and Roberts (IGC, 2023) and are converted at each year's exchange rate. The IGC reference rate is US$0.04 per tonne-km in 2021. For 2022 it is US$0.0567, a time-weighted rate that reflects the report's increase to US$0.06 from March 2022 (two months at US$0.04 and ten at US$0.06). The IGC high rate of US$0.06 is the stress test. For 2021 it is hypothetical because the report applies it only from March 2022. The third rate is K4 per tonne-km from the FAO/UNIDO (2025) soya bean value chain report. That is a smallholder transport benchmark and not a commercial export freight rate, so it works as a high-cost comparison.

At the IGC reference rate, exporting beat the net FRA price in 2021 for India (by K4.23 per kg), South Africa (K1.92) and Tanzania (K1.84). In 2022 only Tanzania did (K1.61). South Africa narrowly failed, short by K0.19. At the IGC high rate the picture is the same with slightly smaller margins. At the K4 smallholder rate exporting loses everywhere in both years. Zimbabwe never wins because its export unit value is below the gross FRA depot price before any cost is counted.

The farthest haul at which exporting still beats FRA shows how much room each route has. In 2022 it is about 2,780 km for Tanzania against an actual haul of 1,100 km. For South Africa it is about 1,550 km against 1,750 km, so that route narrowly fails.

![Farthest haul at which export beats FRA](Images/fig5_breakeven_cost_by_destination.png)

The heatmap shows the wider picture for the weighted average export unit value. The dotted lines mark the route cost of each destination at the IGC reference rate. The blue dashed line marks the actual annual average exchange rate for that year.

![Sensitivity heatmap](Images/fig4_sensitivity_heatmap.png)

### The best destination changes from year to year

Tanzania was the only destination that stayed competitive against the FRA price in both years under both IGC scenarios. India's 2021 result excludes sea freight and would shrink once it is added.

## Decision rule

Cost to export (ZMW per kg) = transport rate (ZMW per tonne-km) divided by 1,000, multiplied by haul distance (km). USD rates are converted at the exchange rate of the year being modelled.

Netback from export (ZMW per kg) = export unit value (USD per kg) x exchange rate (ZMW per USD) minus cost to export.

Net FRA price (ZMW per kg) = FRA price minus the cost of delivering to the depot. The delivery cost is the FAO/UNIDO smallholder rate of K4 per tonne-km, divided by 1,000 and multiplied by an assumed depot distance of 100 km. The K4 per tonne-km rate comes from the FAO/UNIDO report. The 100 km depot distance is an estimate derived from its farm budgets and should be replaced with the actual distance when known. This gives a delivery cost of K0.40 per kg and net FRA prices of K9.60 per kg in 2021 (K10 less K0.40) and K10.60 per kg in 2022 (K11 less K0.40).

Export-specific handling costs are not established in the sources, so they are set to zero. The workbook has a parameter for them. Handling that a farmer group incurs under both options cancels out of the comparison.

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
Images/            the figures used in this README
outputs/           results.xlsx with every result table
```

## Data quality

`src/01_data_checks.py` writes its findings to the `data_checks` sheet of `outputs/results.xlsx`. Issues found include a Malawi 2021 unit value of USD 2.36 per kg (three times the sample median, excluded from competitor charts), two mislabelled district rows in the production data and a district name typo. The FRA price for 2020 is under a third of the 2021 price and still needs checking. The 2022 price of K11 is confirmed by the FAO/UNIDO report. Nsomba and Roberts report Zambian soybean exports at about US$600 per tonne in 2021, close to the USD 0.64 per kg unit value used here. FAOSTAT and the trade data agree on 2021 and 2022 tonnes. Their export values differ by 1.2 percent and 0.2 percent.

## Limitations

- The IGC rates are regional freight benchmarks, not quotations for specific Zambian export routes. The US$0.06 rate applies from March 2022 in the source, and its use for 2021 is a hypothetical stress test. The IGC report describes the US$0.04 to 0.06 range as including border costs. The FAO/UNIDO K4 rate represents smallholder transport and is included as a high-cost comparison.
- Route distances are approximate road distances from Lusaka and need checking. The India haul uses the 1,950 km Lusaka to Dar es Salaam distance given by Nsomba and Roberts (2023). Sea freight to India, export documentation, drying, cleaning and aggregator margins are not included.
- The FRA depot distance of 100 km is derived from the haul implied by the FAO/UNIDO farm budgets. It is not a stated distance. A group more than about 150 km from a depot would see South Africa in 2022 move into positive territory.
- Export-specific handling costs are set to zero because no source establishes them. This favours exporting slightly, so the margins reported for exporting are upper bounds.
- The model uses national export unit values as destination prices. A farmer group may receive different prices depending on quality, quantity, contracts and market access.
- The model describes a farmer group based in Lusaka. Groups in other provinces face different haul distances.
- A single FRA price hides large swings in the local alternative. Processor and market prices are therefore a necessary second benchmark.
- The production data covers one unstated season, so the export share of production is approximate.
- Destination quantities are not in the repository, so concentration measures and an allocation model are not built yet.

## Next steps

- Verify route distances and obtain commercial freight quotations for selected destinations.
- Add processor prices as a second local option and rerun the decision rule.
- Add destination quantities and build an allocation model that maximises total net returns subject to market capacity limits.
- Use monthly exchange rates and extend the years covered.
- Add uncertainty in export unit values, transport costs and exchange rates.

*Analysis by Shimanga Mubitana. Transport-cost benchmarks are from Nsomba and Roberts (2023), Building Competitive Agricultural Markets for Zambia, Unlocking Export Potential (IGC and CCRED). The smallholder transport benchmark is from FAO and UNIDO (2025), The Soya Bean Value Chain in Zambia, Analysis and Strategy Design 2024 to 2033. Exchange rates are annual averages from Penn World Table 11.0. A farmer-facing summary of this analysis is in the Agriculture in Zambia article on Zambia's soya bean export pulse.*
