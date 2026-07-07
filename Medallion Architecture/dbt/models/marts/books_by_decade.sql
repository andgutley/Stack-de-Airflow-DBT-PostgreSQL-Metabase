SELECT
    decade,
    COUNT(*) AS total_books
FROM {{ ref('stg_books') }}
WHERE decade IS NOT NULL
GROUP BY decade
ORDER BY decade
