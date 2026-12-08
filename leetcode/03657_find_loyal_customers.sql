select customer_id
from customer_transactions
group by customer_id
having sum(transaction_type = 'refund') / COUNT(*) < 0.2
    and datediff(max(transaction_date), min(transaction_date)) > 29
    and count(transaction_id = 'purchase') > 2
order by customer_id asc;
