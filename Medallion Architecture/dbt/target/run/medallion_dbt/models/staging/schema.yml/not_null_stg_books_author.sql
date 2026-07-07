select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select author
from "medallion_db"."staging"."stg_books"
where author is null



      
    ) dbt_internal_test