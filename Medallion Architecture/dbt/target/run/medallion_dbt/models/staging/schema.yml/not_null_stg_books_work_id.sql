select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select work_id
from "medallion_db"."staging"."stg_books"
where work_id is null



      
    ) dbt_internal_test