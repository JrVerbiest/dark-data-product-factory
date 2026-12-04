select * from {{ ref('stg_weer') }} where neerslag_mm < 0
