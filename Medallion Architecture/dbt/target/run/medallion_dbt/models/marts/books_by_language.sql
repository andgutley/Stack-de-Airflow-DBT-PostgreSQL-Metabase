
  
    

  create  table "medallion_db"."marts"."books_by_language__dbt_tmp"
  
  
    as
  
  (
    SELECT
    language,
    COUNT(*) AS total_books
FROM "medallion_db"."staging"."stg_books"
GROUP BY language
ORDER BY total_books DESC
  );
  