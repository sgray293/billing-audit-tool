SELECT
    c.name          AS client_name,
    br.service_date,
    br.service_code,
    COUNT(*)        AS occurrence_count
FROM billing_records br
JOIN clients c ON br.client_id = c.client_id
GROUP BY br.client_id, br.service_date, br.service_code
HAVING COUNT(*) > 1
ORDER BY occurrence_count DESC;