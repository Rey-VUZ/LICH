-- 1. Все товары категории «Электроника»
SELECT *
FROM products
WHERE category = 'электроника';

-- 2. Товары категории «Одежда», в названии которых есть слово «женские»
SELECT *
FROM products
WHERE category = 'одежда'
  AND name ILIKE '%женские%';

-- 3. Товары категорий «Продукты» или «Книги»
SELECT *
FROM products
WHERE category IN ('продукты', 'книги');

-- 4. Все товары, которые НЕ относятся к категории «Бытовая техника»
SELECT *
FROM products
WHERE category <> 'бытовая техника';

-- 5. Товары из категорий «Электроника», «Одежда», «Книги»
SELECT *
FROM products
WHERE category IN ('электроника', 'одежда', 'книги');

-- 6. («Электроника» и в названии есть «Samsung») ИЛИ «Бытовая техника»
SELECT *
FROM products
WHERE (category = 'электроника' AND name ILIKE '%Samsung%')
   OR category = 'бытовая техника';

-- 7. (Одна из категорий «Электроника», «Одежда», «Бытовая техника»
--     И id от 1 до 15
--     И название не содержит «Samsung»)
--    ИЛИ категория «Книги»
SELECT *
FROM products
WHERE (
        category IN ('электроника', 'одежда', 'бытовая техника')
        AND id BETWEEN 1 AND 15
        AND name NOT ILIKE '%Samsung%'
      )
   OR category = 'книги';