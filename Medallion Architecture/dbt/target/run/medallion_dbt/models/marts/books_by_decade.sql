
  
    

  create  table "medallion_db"."marts"."books_by_decade__dbt_tmp"
  
  
    as
  
  (
    SELECT
    decade,
    COUNT(*) AS total_books
FROM "medallion_db"."staging"."stg_books"
WHERE decade IS NOT NULL
GROUP BY decade
ORDER BY decade
  );
  