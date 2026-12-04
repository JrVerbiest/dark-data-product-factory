-- First names of all residents, men and women added up per name (a name in both files is one name).
select
    voornaam,
    sum(frequentie) as frequentie,
    rank() over (order by sum(frequentie) desc) as rang,
    sum(frequentie)::double / sum(sum(frequentie)) over () as aandeel
from {{ ref('stg_voornamen') }}
group by voornaam
