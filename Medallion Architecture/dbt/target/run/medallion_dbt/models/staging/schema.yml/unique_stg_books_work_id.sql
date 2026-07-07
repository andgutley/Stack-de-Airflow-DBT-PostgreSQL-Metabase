select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

select
    work_id as unique_field,
    count(*) as n_records

from "medallion_db"."staging"."stg_books"
where work_id is not null
group by work_id
having count(*) > 1



      
    ) dbt_internal_test