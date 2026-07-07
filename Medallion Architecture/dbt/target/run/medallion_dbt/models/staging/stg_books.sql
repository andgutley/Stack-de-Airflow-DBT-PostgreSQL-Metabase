
  create view "medallion_db"."staging"."stg_books__dbt_tmp"
    
    
  as (
    SELECT
    work_id,
    TRIM(title) AS title,
    COALESCE(TRIM(author), 'Unknown') AS author,
    first_publish_year,
    edition_count,
    COALESCE(language, 'Unknown') AS language,
    (first_publish_year / 10) * 10 AS decade
FROM "medallion_db"."raw"."books"
WHERE title IS NOT NULL
  );