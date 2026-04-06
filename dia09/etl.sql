SELECT seller_id,
        sum(t1.price) as  TotalRevenue,
        count(DISTINCT t1.order_Id) AS qtSalles
FROM tb_order_items as t1

GROUP BY seller_id
