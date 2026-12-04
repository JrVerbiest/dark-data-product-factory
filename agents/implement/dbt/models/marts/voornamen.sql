-- First names of Leuven's residents per gender, with rank and share inside that gender.
select
    geslacht,
    voornaam,
    frequentie,
    rank() over (partition by geslacht order by frequentie desc) as rang_in_geslacht,
    frequentie::double / sum(frequentie) over (partition by geslacht) as aandeel_in_geslacht,
    geslacht || '|' || voornaam as sleutel
from {{ ref('stg_voornamen') }}
