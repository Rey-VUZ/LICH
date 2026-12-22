-- 1. Количество записей в таблице prices для каждого товара (product_id)
SELECT product_id, COUNT(*) AS prices_count
FROM prices
GROUP BY product_id
ORDER BY product_id ASC;

-- 2. Средняя цена товаров (AVG(price)) для каждого product_id
SELECT product_id, AVG(price) AS avg_price
FROM prices
GROUP BY product_id
ORDER BY product_id ASC;

-- 3. Минимальная цена (MIN) для каждого товара (product_id)
SELECT product_id, MIN(price) AS min_price
FROM prices
GROUP BY product_id
ORDER BY product_id ASC;

-- 4. Максимальная цена (MAX) для каждого товара (product_id)
SELECT product_id, MAX(price) AS max_price
FROM prices
GROUP BY product_id
ORDER BY product_id ASC;