-- Households, cars and cars per household per statistical sector, within one year.
-- Compare sectors only inside the same year: the 2025 sector codes are redrawn and do not join to 2022.
-- Sector ZZZZ ("niet te lokaliseren") is not a neighbourhood: is_buurt is false, keep it out of rankings.
select
    jaar,
    cd_sector,
    sector_naam,
    huishoudens,
    wagens,
    wagens::double / nullif(huishoudens, 0) as wagens_per_huishouden,
    cd_sector not like '%ZZZZ' as is_buurt
from {{ ref('stg_auto_huishoudens') }}
