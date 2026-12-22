-- Список цен товаров с использованием алиасов таблиц p и pr
SELECT
    p.name AS "название товара",
    pr.price AS "цена"
FROM products AS p
JOIN prices AS pr ON p.id = pr.product_id
ORDER BY p.id, pr.price;