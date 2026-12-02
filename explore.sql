-- Look at the city's data. Put the cursor in a statement and press Ctrl+Enter (Cmd+Enter on a Mac).
-- The tables are the CSV files in data/raw, listed in data/README.md.

-- Which tables are there?
SHOW TABLES;

-- What does one look like?
SELECT * FROM telraam_uren LIMIT 100;

-- A summary of every column: type, min, max, nulls.
SUMMARIZE weer;

-- Counters and their streets.
SELECT * FROM telraam_segmenten;
