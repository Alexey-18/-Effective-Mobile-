-- Задание 1. Абитуриенты
SELECT
    id,
    scores,
    RANK() OVER (ORDER BY scores DESC) AS rank
FROM examination;

-- Задание 3. Покупки
SELECT
    a.client_id
FROM account a
LEFT JOIN transaction t
    ON  t.account_id = a.id
    AND t.type = 'POS'
    AND t.transaction_date >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '1 month'
    AND t.transaction_date <  DATE_TRUNC('month', CURRENT_DATE)
GROUP BY a.client_id
HAVING SUM(COALESCE(t.amount, 0)) < 5000;