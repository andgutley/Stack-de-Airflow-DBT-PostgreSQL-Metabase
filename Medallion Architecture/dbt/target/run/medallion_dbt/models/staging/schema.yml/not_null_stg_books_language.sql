select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select language
from "medallion_db"."staging"."stg_books"
where language is null



      
    ) dbt_internal_test