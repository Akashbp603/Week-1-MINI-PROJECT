CREATE table brands (
    brand_id SERIAL PRIMARY KEY,
    brand_name VARCHAR(255) NOT NULL UNIQUE
);

CREATE table mobiles (
    mobile_id SERIAL PRIMARY KEY,
    brand_id INT REFERENCES Brands(brand_id),
    model varchar(50) NOT NULL,
    price INT NOT NULL,
    quantity INT NOT NULL
);

INSERT INTO brands (brand_name) VALUES
('Samsung'),
('Apple'),
('OnePlus'),
('Vivo'),
('Redemi');

INSERT INTO mobiles (brand_id, model, price, quantity) VALUES
(1, 'Samsung Galaxy S21', 55000, 10),
(1, 'iphone 15', 60000, 5),
(2, 'iPhone 12', 699, 8),
(2, 'nord 4', 30000, 8),
(3, 'v 40', 35000, 12),
(4, 'note 14', 20000, 15);

---sql join demonstartion---
SELECT
	m.model,
    m.price,
    m.quantity,
	b.brand_name
FROM mobiles AS m
INNER JOIN brands AS b
ON m.brand_id = b.brand_id;