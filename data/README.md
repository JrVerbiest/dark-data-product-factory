# The City of Leuven's data

One CSV file per table. Every agent gets a fresh copy in `data/` of its workspace.

| Table | What | Source |
|---|---|---|
| `bevolking_2022`, `bevolking_2023`, `bevolking_2024` | Residents per statistical sector on 1 January | **Real**: Statbel, "Bevolking per statistische sector" |
| `auto_huishoudens_2022`, `auto_huishoudens_2025` | Households and cars per statistical sector | **Real**: Statbel, "Aantal wagens per huishouden per statistische sector" |
| `voornamen_vrouwen`, `voornamen_mannen` | First names of Leuven's residents, 2026 | **Real**: Statbel, "Voornamen van de totale bevolking per gemeente" |
| `telraam_segmenten`, `telraam_uren` | Hourly counts of bikes, cars, heavy vehicles and pedestrians from counters in residents' windows, 12 streets, 2024 and 2025 | **Real**: [Telraam](https://telraam.net) (CC BY 4.0); street names from OpenStreetMap (ODbL) |
| `weer` | Daily rain and mean temperature in Leuven, 2024 and 2025 | **Real**: [Open-Meteo](https://open-meteo.com) (CC BY 4.0) |
| `parkings`, `parking_capaciteit`, `parking_bezetting` | City parkings, their capacity over time, free places per hour in 2025 | Synthetic |
| `koten` | Registered student rooms and studios per sector | Synthetic, placed like the rooms with a Vlaams kotlabel (Wonen in Vlaanderen, Modellicentie Gratis Hergebruik) |
| `meldingen` | Reports to the city (litter, potholes, lighting...), 2024 and 2025 | Synthetic |

The real tables are kept as published, Leuven rows only, converted to UTF-8; the Telraam times
are the API's UTC times without the `Z`. The synthetic tables use real parking and sector names
with made-up numbers: don't quote them as facts about Leuven.
