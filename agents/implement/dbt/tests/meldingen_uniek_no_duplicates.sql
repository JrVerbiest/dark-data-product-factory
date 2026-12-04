-- A kept report must not repeat an earlier kept resident report of the same categorie and sector within 3 days.
-- (Repeats of a duplicate are also dropped, so any pair of kept reports closer than 3 days means the rule broke.)
select a.melding_id, b.melding_id as eerder_melding_id
from {{ ref('meldingen_uniek') }} a
join {{ ref('meldingen_uniek') }} b
    on a.categorie = b.categorie and a.cd_sector = b.cd_sector
   and b.gemeld_op <= a.gemeld_op and a.gemeld_op - b.gemeld_op <= 3
   and a.melding_id <> b.melding_id
