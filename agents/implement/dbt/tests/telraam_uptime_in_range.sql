-- Uptime is a share of the hour. Telraam's own rounding gives a few hours slightly above 1 (up to 1.16 in
-- the data), so only a negative value or one far above 1 means a broken file.
select * from {{ ref('stg_telraam') }} where uptime < 0 or uptime > 1.5
