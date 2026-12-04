-- Occupancy is a share: free places above capacity or below zero means a wrong capacity row or a broken feed.
select * from {{ ref('parking_uur') }} where bezetting < 0 or bezetting > 1
