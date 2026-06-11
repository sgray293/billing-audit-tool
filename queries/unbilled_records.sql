SELECT
    br.record_id,
    c.name          AS client_name,
    c.program,
    s.name          AS staff_name,
    br.service_date,
    br.service_code,
    br.duration_mins
FROM billing_records br
JOIN clients c ON br.client_id = c.client_id
JOIN staff   s ON br.staff_id  = s.staff_id
WHERE br.billed = 0
  AND br.duration_mins > 0
ORDER BY br.service_date DESC;