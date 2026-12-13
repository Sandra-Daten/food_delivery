
USE food_delivery;

#=============================================================================================================
-- 19. Increase the price of every menu item at "Pizzeria Napoli" by 10%.
#=============================================================================================================

-- Preview the current and new prices.
# SELECT
#     r.name AS restaurant_name,
#     mi.item_name,
#     mi.price AS current_price,
#     ROUND(mi.price * 1.10, 2) AS new_price_to_be
# FROM restaurants AS r
# INNER JOIN menu_items AS mi
#     ON r.restaurant_id = mi.restaurant_id
# WHERE r.name = 'Pizzeria Napoli';

-- Apply the price increase
# UPDATE menu_items AS
# mi
# INNER JOIN restaurants AS
# r
#     ON r.restaurant_id = mi.restaurant_id
# SET mi.price = ROUND(mi.price * 1.10, 2)
# WHERE r.name = 'Pizzeria Napoli';

-- Restore the original prices because the price increase was applied
-- before Part III (Python analysis) was completed.
## SELECT mi.item_id, mi.item_name, mi.price
## FROM menu_items AS
# mi
## JOIN restaurants AS
# r
##     ON r.restaurant_id = mi.restaurant_id
## WHERE r.name = 'Pizzeria Napoli';

## UPDATE food_delivery.menu_items
## SET price = CASE item_id
##     WHEN 301 THEN 850.00
##     WHEN 302 THEN 990.00
##     WHEN 303 THEN 450.00
##    WHEN 304 THEN 420.00
##
## WHERE restaurant_id = 1
##   AND item_id IN (301, 302, 303, 304);

## SELECT item_id, item_name, price
## FROM food_delivery.menu_items
## WHERE restaurant_id = 1
## ORDER BY item_id;

#=============================================================================================================
-- 20. Delete menu items that have never been ordered.
#=============================================================================================================

-- Preview the current menu items that have never been ordered.
# SELECT
#     mi.item_id,
#     oi.order_item_id
# FROM menu_items AS mi
# LEFT JOIN order_items AS oi
# ON mi.item_id = oi.item_id
# WHERE oi.order_item_id IS NULL;

-- Delete the menu items identified by the SELECT above.
# DELETE mi
# FROM menu_items AS mi
# LEFT JOIN order_items AS oi
# ON mi.item_id = oi.item_id
# WHERE oi.order_item_id IS NULL;

#=============================================================================================================
-- 21. Add a VARCHAR column named phone to the customers table.
#=============================================================================================================
-- Preview the current columns in the customers table.
# SELECT COLUMN_NAME, COLUMN_TYPE, IS_NULLABLE
# FROM information_schema.COLUMNS
# WHERE TABLE_SCHEMA = 'food_delivery'
#   AND TABLE_NAME = 'customers'
# ORDER BY ORDINAL_POSITION;

-- Add the phone column.
# ALTER TABLE customers
# ADD phone VARCHAR(16);


#=============================================================================================================
-- 22. Change the vehicle for the courier with ID 8 to "skuter".
#=============================================================================================================

-- Preview the vehicle change for courier 8.
# SELECT
#     cr.courier_id,
#     cr.first_name,
#     cr.vehicle AS current_vehicle,
#     'skuter' AS new_vehicle
# FROM couriers AS cr
# WHERE cr.courier_id = 8;

-- Apply the vehicle change.
# UPDATE couriers AS cr
# SET cr.vehicle = 'skuter'
# WHERE cr.courier_id = 8;

#=============================================================================================================
-- 23. Run SELECT * on each table you modified to show the results.
#=============================================================================================================

# -- 23. Show the results in all modified tables.
SELECT * FROM menu_items;
SELECT * FROM customers;
SELECT * FROM couriers;