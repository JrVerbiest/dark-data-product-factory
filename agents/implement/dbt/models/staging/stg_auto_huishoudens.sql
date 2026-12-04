-- Statbel households and cars per statistical sector, 2022 and 2025, in one shape.
-- The files differ: 2022 is delimited by | with total_huisH / total_wagens; 2025 by ; with ms_tot_hh /
-- ms_tot_cars, a sector name, and redrawn sector codes (they do NOT join to the older years).
-- Both have a BOM in the header (all_varchar + the column names below handle it).
select
    2022 as jaar,
    cd_sector,
    cast(null as varchar) as sector_naam,
    total_huisH::integer as huishoudens,
    total_wagens::integer as wagens
from read_csv('data/auto_huishoudens_2022.csv', delim='|', header=true, all_varchar=true)
union all
select
    2025 as jaar,
    cd_sector,
    tx_sec_descr_nl as sector_naam,
    ms_tot_hh::integer as huishoudens,
    ms_tot_cars::integer as wagens
from read_csv('data/auto_huishoudens_2025.csv', delim=';', header=true, all_varchar=true)
