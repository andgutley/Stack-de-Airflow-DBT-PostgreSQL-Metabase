
    
    

select
    work_id as unique_field,
    count(*) as n_records

from "medallion_db"."staging"."stg_books"
where work_id is not null
group by work_id
having count(*) > 1


