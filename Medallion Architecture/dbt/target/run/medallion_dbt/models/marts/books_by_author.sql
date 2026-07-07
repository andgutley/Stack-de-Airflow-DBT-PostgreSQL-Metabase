
  
    

  create  table "medallion_db"."marts"."books_by_author__dbt_tmp"
  
  
    as
  
  (
    SELECT
    author,
    COUNT(*) AS total_books
FROM "medallion_db"."staging"."stg_books"
GROUP BY author
ORDER BY total_books DESC
  );
  