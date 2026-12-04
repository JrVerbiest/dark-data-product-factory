-- Households and cars for the whole city per year. This is the only valid 2022 vs 2025 comparison:
-- the sector codes of 2025 do not match those of 2022. Sector ZZZZ counts here: its people live in Leuven.
select
    jaar,
    sum(huishoudens) as huishoudens,
    sum(wagens) as wagens,
    sum(wagens)::double / sum(huishoudens) as wagens_per_huishouden
from {{ ref('stg_auto_huishoudens') }}
group by jaar
