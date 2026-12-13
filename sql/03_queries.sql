
USE food_delivery;

#=============================================================================================================
-- 1. Show each menu item along with the name of the restaurant it belongs to.
#=============================================================================================================

SELECT
     mi.item_id,
     mi.item_name AS menu_name,
     r.name restaurant_name
 FROM menu_items AS mi
 LEFT JOIN restaurants AS r
 ON mi.restaurant_id = r.restaurant_id;

#=============================================================================================================
--  2. Show the number of menu items per restaurant.
--     Include restaurants with no menu item and show a count of 0 for them.
#=============================================================================================================

SELECT
    r.name AS restaurant_name,
    COUNT(mi.item_id) AS menu_item_count
 FROM restaurants AS r
 LEFT JOIN menu_items AS mi
 ON r.restaurant_id = mi.restaurant_id
GROUP BY r.restaurant_id, restaurant_name;

#=============================================================================================================
--  3. Show all orders that have not been rated.
#=============================================================================================================

SELECT
    o.order_id,
    o.rating
FROM orders AS o
WHERE o.rating IS NULL;

#=============================================================================================================
-- 4. Show customers who registered after 2025-06-01, sorted by registration date
--    from earliest to latest.
#=============================================================================================================

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.registration_date
FROM customers AS c
WHERE c.registration_date > '2025-06-01'
ORDER BY c.registration_date ASC;

#=============================================================================================================
-- 5. Show all menu items whose names start with "Pizza" or contain the word "salata".
#=============================================================================================================

SELECT
    mi.item_id,
    mi.item_name
FROM menu_items AS mi
WHERE mi.item_name LIKE 'Pizza%' or mi.item_name LIKE '%salata%';

#=============================================================================================================
-- 6. Show the minimum, maximum, and average price for each menu item category.
#=============================================================================================================

SELECT
    mi.category,
    MIN(mi.price) AS min_price,
    MAX(mi.price) AS max_price,
    ROUND(AVG(mi.price),2) AS avg_price
FROM menu_items AS mi
GROUP BY mi.category;

#=============================================================================================================
-- 7. Show couriers who made more than 8 deliveries. Include their first name,
--    last name, and number of deliveries.
#=============================================================================================================

SELECT
    cr.courier_id,
    cr.first_name,
    cr.last_name,
    COUNT(o.order_id) AS num_of_deliveries
FROM couriers AS cr
INNER JOIN orders AS o
ON cr.courier_id = o.courier_id
GROUP BY o.courier_id
HAVING num_of_deliveries > 8
ORDER BY num_of_deliveries DESC;

#=============================================================================================================
-- 8. Show menu items priced above the average price of all menu items.
#=============================================================================================================

SELECT
    mi.item_name,
    mi.price
FROM menu_items AS mi
WHERE mi.price > (
    SELECT
        AVG(m.price)
    FROM menu_items AS m
);

#=============================================================================================================
-- 9. Show customers who have never placed an order.
#=============================================================================================================

SELECT
    c.first_name,
    c.last_name,
    o.order_date
FROM customers AS c
LEFT JOIN orders AS o
ON c.customer_id = o.customer_id
WHERE o.order_date IS NULL;

#=============================================================================================================
-- 10. Show the total food value for each order using SUM(price * quantity).
--     Sort from highest to lowest.
#=============================================================================================================

SELECT
    o.order_id,
    SUM(mi.price * oi.quantity) AS total_value
FROM orders AS o
LEFT JOIN order_items AS oi
ON o.order_id = oi.order_id
LEFT JOIN menu_items AS mi
ON oi.item_id = mi.item_id
GROUP BY o.order_id
ORDER BY total_value DESC;

-- Comparing sql results with the task 3.2. from the 'analysis.py' file
SELECT SUM(order_totals.total_value) AS total_food_value
FROM (
    SELECT
    o.order_id,
    SUM(mi.price * oi.quantity) AS total_value
FROM orders AS o
LEFT JOIN order_items AS oi
ON o.order_id = oi.order_id
LEFT JOIN menu_items AS mi
ON oi.item_id = mi.item_id
GROUP BY o.order_id
) AS order_totals;

#=============================================================================================================
-- 11. Show the average rating for each restaurant, from highest to lowest.
--     What does AVG do with NULL values? Write your answer in a comment.
#=============================================================================================================

SELECT
    r.name,
    ROUND(AVG(o.rating),1) AS avg_rating
FROM restaurants AS r
LEFT JOIN orders AS o
ON r.restaurant_id = o.restaurant_id
GROUP BY r.name
ORDER BY avg_rating DESC;

# AVG ignores NULL values. If a restaurant has no ratings, AVG returns NULL.

#=============================================================================================================
-- 12. Show the average delivery time by vehicle type (bicycle, scooter, car).
#=============================================================================================================

SELECT
    cr.vehicle,
    ROUND(AVG(o.delivery_minutes), 2) AS avg_delivery_minutes
FROM couriers AS cr
LEFT JOIN orders AS o
    ON cr.courier_id = o.courier_id
GROUP BY cr.vehicle;

#=============================================================================================================
-- 13. Count the orders placed by customers in each city.
#=============================================================================================================

SELECT
    c.city,
    COUNT(o.order_id) AS num_of_orders
FROM customers AS c
LEFT JOIN orders AS o
ON c.customer_id = o.customer_id
GROUP BY c.city;

#=============================================================================================================
-- 14. Show the top 5 best-selling menu items by total quantity ordered (LIMIT 5).
#=============================================================================================================

SELECT
    mi.item_id,
    mi.item_name,
    SUM(oi.quantity) AS total_quantity
FROM menu_items AS mi
INNER JOIN order_items AS oi
ON mi.item_id = oi.item_id
GROUP BY mi.item_id, mi.item_name
ORDER BY total_quantity DESC
LIMIT 5;


#=============================================================================================================
-- 15. Show restaurants with an average rating below 3.5 (HAVING).
#=============================================================================================================

SELECT
    r.restaurant_id,
    r.name,
    ROUND(AVG(o.rating), 2) AS avg_rating
FROM restaurants AS r
INNER JOIN orders AS o
ON r.restaurant_id = o.restaurant_id
GROUP BY r.restaurant_id
HAVING AVG(o.rating) < 3.5;

#=============================================================================================================
-- 16. Show the total food value for each restaurant, from highest to lowest.
#=============================================================================================================

SELECT
    r.restaurant_id,
    r.name AS restaurant_name,
    SUM(mi.price * oi.quantity) AS total_food_value
FROM restaurants AS r
LEFT JOIN orders AS o
ON r.restaurant_id = o.restaurant_id
LEFT JOIN order_items AS oi
ON o.order_id = oi.order_id
LEFT JOIN menu_items AS mi
ON oi.item_id = mi.item_id
GROUP BY r.restaurant_id, r.name
ORDER BY total_food_value DESC
LIMIT 1;

#=============================================================================================================
-- 17. Show the top 10 customers by total spending on food. Include their
--     first name, last name, number of orders, and total amount spent on food.
#=============================================================================================================

SELECT
    c.first_name,
    c.last_name,
    COUNT(DISTINCT o.order_id) AS num_of_orders,
    SUM(oi.quantity * mi.price) AS total_food_value
FROM customers AS c
LEFT JOIN orders AS o
ON c.customer_id = o.customer_id
lEFT JOIN order_items AS oi
ON o.order_id = oi.order_id
LEFT JOIN menu_items AS mi
ON mi.item_id = oi.item_id
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name
ORDER BY total_food_value DESC
LIMIT 10;

#=============================================================================================================
-- 18. Show the total revenue from delivery fees using SUM(delivery_fee).
#=============================================================================================================

SELECT
    SUM(o.delivery_fee) AS total_revenue_from_del_fees
FROM orders AS o;