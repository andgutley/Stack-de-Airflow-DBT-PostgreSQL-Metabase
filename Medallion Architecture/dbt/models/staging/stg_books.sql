SELECT
    work_id,
    TRIM(title) AS title,
    COALESCE(TRIM(author), 'Unknown') AS author,
    first_publish_year,
    edition_count,
    COALESCE(language, 'Unknown') AS language,
    (first_publish_year / 10) * 10 AS decade
FROM {{ source('raw', 'books') }}
WHERE title IS NOT NULL
