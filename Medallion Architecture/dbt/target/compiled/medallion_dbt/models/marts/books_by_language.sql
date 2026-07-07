SELECT
    language,
    COUNT(*) AS total_books
FROM "medallion_db"."staging"."stg_books"
GROUP BY language
ORDER BY total_books DESC