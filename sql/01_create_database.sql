
CREATE DATABASE IF NOT EXISTS food_delivery
    DEFAULT CHARACTER SET utf8mb4;


-- 2.3. - checking if empty values form the 'rating' column are recognized as NULL value

-- SELECT * FROM food_delivery.orders
-- WHERE rating IS NULL