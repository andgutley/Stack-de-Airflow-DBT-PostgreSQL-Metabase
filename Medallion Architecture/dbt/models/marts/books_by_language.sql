SELECT
    language,
    COUNT(*) AS total_books
FROM {{ ref('stg_books') }}
GROUP BY language
ORDER BY total_books DESC
