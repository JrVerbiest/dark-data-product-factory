-- Working days to solve can be 0 (solved the day it came in) but never negative, and a solved report cannot
-- have been solved before it was reported.
select * from {{ ref('meldingen_oplostijd') }} where werkdagen_tot_oplossing < 0 or opgelost_op < gemeld_op
