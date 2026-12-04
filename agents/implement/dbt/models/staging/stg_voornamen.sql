-- First names of Leuven's residents (Statbel, 2026): one row per first name and gender.
-- A name can occur in both files (e.g. a unisex name): the two rows are different groups of people.
select 'man' as geslacht, TX_FST_NAME as voornaam, MS_FREQUENCY::integer as frequentie
from read_csv('data/voornamen_mannen.csv', delim='|', header=true, all_varchar=true)
union all
select 'vrouw' as geslacht, TX_FST_NAME as voornaam, MS_FREQUENCY::integer as frequentie
from read_csv('data/voornamen_vrouwen.csv', delim='|', header=true, all_varchar=true)
