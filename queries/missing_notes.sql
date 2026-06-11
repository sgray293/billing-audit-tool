SELECT
    br.record_id,
    c.name          AS client_name,
    c.program,
    s.name          AS staff_name,
    br.service_date,
    br.service_code
FROM billing_records br
JOIN clients c ON br.client_id = c.client_id
JOIN staff   s ON br.staff_id  = s.staff_id
WHERE br.notes IS NULL
ORDER BY br.service_date DESC;