SELECT
    author,
    COUNT(*) AS total_books
FROM {{ ref('stg_books') }}
GROUP BY author
ORDER BY total_books DESC
