CREATE TABLE `ingredient` (
  `ingredient_id` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `current_stock` int NOT NULL
);

CREATE TABLE `supplier` (
  `supplier_id` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `order_lead_time` int NOT NULL,
  `email` varchar(255) NOT NULL,
  `phone_number` varchar(20) NOT NULL,
  `house_number` varchar(255) NOT NULL,
  `address_line_1` varchar(255) NOT NULL,
  `address_line_2` varchar(255),
  `county` varchar(255) NOT NULL,
  `post_code` varchar(255) NOT NULL
);

CREATE TABLE `supplier_inventory` (
  `supplier_id` int,
  `ingredient_id` int,
  `pack_size` int NOT NULL,
  `price` decimal(6,2) NOT NULL,
  PRIMARY KEY (`supplier_id`, `ingredient_id`)
);

CREATE TABLE `product` (
  `product_id` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `description` varchar(255),
  `daily_sales` int NOT NULL
);

CREATE TABLE `product_ingredient` (
  `ingredient_id` int,
  `product_id` int,
  `quantity` int NOT NULL,
  PRIMARY KEY (`ingredient_id`, `product_id`)
);

ALTER TABLE `supplier_inventory` ADD FOREIGN KEY (`supplier_id`) REFERENCES `supplier` (`supplier_id`) ON DELETE CASCADE;

ALTER TABLE `supplier_inventory` ADD FOREIGN KEY (`ingredient_id`) REFERENCES `ingredient` (`ingredient_id`) ON DELETE CASCADE;

ALTER TABLE `product_ingredient` ADD FOREIGN KEY (`ingredient_id`) REFERENCES `ingredient` (`ingredient_id`) ON DELETE RESTRICT;

ALTER TABLE `product_ingredient` ADD FOREIGN KEY (`product_id`) REFERENCES `product` (`product_id`) ON DELETE CASCADE;

-- Disable foreign key checks for INSERT
SET FOREIGN_KEY_CHECKS = 0;

INSERT INTO `ingredient` (`ingredient_id`, `name`, `current_stock`)
VALUES
  (1, 'Plain Flour', 25000),
  (2, 'Strong Bread Flour', 20000),
  (3, 'Butter', 8000),
  (4, 'Puff Pastry', 10000),
  (5, 'Bacon', 5000),
  (6, 'Cheddar Cheese', 6000),
  (7, 'Sausage Meat', 8000),
  (8, 'Eggs', 5000),
  (9, 'Milk', 10000),
  (10, 'Caster Sugar', 12000),
  (11, 'Icing Sugar', 5000),
  (12, 'Yeast', 2000),
  (13, 'Salt', 3000),
  (14, 'Chocolate', 7000),
  (15, 'Cocoa Powder', 4000),
  (16, 'Vanilla Extract', 1000),
  (17, 'Apples', 8000),
  (18, 'Cinnamon', 1500),
  (19, 'Raisins', 4000),
  (20, 'Cream Cheese', 5000),
  (21, 'Lemons', 3000),
  (22, 'Spinach', 4000),
  (23, 'Feta Cheese', 4000),
  (24, 'Tomatoes', 5000),
  (25, 'Onions', 6000);
INSERT INTO `supplier` (`supplier_id`, `name`, `order_lead_time`, `email`, `phone_number`, `house_number`, `address_line_1`, `address_line_2`, `county`, `post_code`)
VALUES
  (1, 'Dough Re Mi Supplies', 2, 'orders@doughremi.example', '1612345678', '12', 'Baker Street', 'Unit 3', 'Greater Manchester', 'M1 2AB'),
  (2, 'The Rolling Scone Ltd', 4, 'sales@rollingscone.example', '1512345678', '24', 'Flour Mill Road', 'Warehouse B', 'Merseyside', 'L1 4CD'),
  (3, 'Yeast of Our Worries', 3, 'hello@yeastworries.example', '1212345678', '8', 'Bakery Lane', NULL, 'West Midlands', 'B2 5EF'),
  (4, 'Crust Issues Wholesale', 5, 'orders@crustissues.example', '1312345678', '31', 'Millers Way', 'Unit 2', 'Nottinghamshire', 'NG1 6GH'),
  (5, 'The Daily Loaf Co.', 1, 'info@dailyloaf.example', '1912345678', '17', 'Grain Avenue', NULL, 'Tyne and Wear', 'NE1 7JK'),
  (6, 'Batter Late Than Never', 6, 'contact@batterlate.example', '1812345678', '42', 'Patisserie Road', 'Suite 5', 'Lancashire', 'PR1 8LM');
INSERT INTO `supplier_inventory` (`supplier_id`, `ingredient_id`, `pack_size`, `price`)
VALUES
  (1, 1, 25000, 18.5),
  (1, 2, 25000, 20),
  (1, 10, 10000, 12.5),
  (1, 12, 1000, 8.5),
  (1, 13, 5000, 4.25),
  (1, 17, 10000, 15),
  (1, 18, 1000, 9.5),
  (1, 19, 5000, 11),
  (2, 3, 10000, 42),
  (2, 5, 5000, 38.5),
  (2, 6, 5000, 29),
  (2, 7, 5000, 32),
  (2, 20, 5000, 26),
  (2, 23, 5000, 31),
  (3, 8, 6000, 18),
  (3, 9, 10000, 12),
  (3, 16, 500, 14.5),
  (3, 21, 5000, 13),
  (4, 4, 10000, 24),
  (4, 14, 5000, 35),
  (4, 15, 5000, 22),
  (4, 11, 5000, 13.5),
  (5, 22, 5000, 12),
  (5, 24, 10000, 14),
  (5, 25, 10000, 10.5),
  (5, 17, 5000, 8.5),
  (6, 1, 25000, 19.25),
  (6, 3, 5000, 22.5),
  (6, 8, 3000, 9.75),
  (6, 10, 25000, 27),
  (6, 14, 10000, 64),
  (6, 19, 5000, 12.5);
INSERT INTO `product` (`product_id`, `name`, `description`, `daily_sales`)
VALUES
  (1, 'Bacon Turnover', 'Premium smoked back bacon smothered in cheese and wrapped in delicious puff pastry', 7),
  (2, 'Sausage Roll', 'Seasoned sausage meat wrapped in golden puff pastry', 15),
  (3, 'Cheese and Onion Pasty', 'Mature cheddar and caramelised onion in a buttery pastry case', 10),
  (4, 'Spinach and Feta Parcel', 'Fresh spinach and feta cheese wrapped in flaky puff pastry', 6),
  (5, 'Apple Turnover', 'Sweet apple and cinnamon filling encased in puff pastry', 9),
  (6, 'Chocolate Croissant', 'Buttery pastry filled with rich chocolate', 12),
  (7, 'Cinnamon Swirl', 'Soft enriched dough rolled with cinnamon sugar and butter', 11),
  (8, 'Chocolate Brownie', 'Rich chocolate brownie with a dense fudgy centre', 14),
  (9, 'Vanilla Cupcake', 'Light vanilla sponge topped with sweet vanilla icing', 12),
  (10, 'Lemon Drizzle Cake', 'Moist lemon sponge finished with a tangy lemon icing', 8),
  (11, 'Raisin Danish', 'Flaky pastry filled with sweet raisins and cream cheese', 7),
  (12, 'Cheese Scone', 'Traditional savoury scone made with mature cheddar', 10),
  (13, 'Plain Croissant', 'Classic buttery, flaky French-style croissant', 13),
  (14, 'Apple Cinnamon Muffin', 'Soft muffin filled with apple pieces and warming cinnamon', 8),
  (15, 'Chocolate Chip Cookie', 'Golden cookie packed with chocolate chunks', 16),
  (16, 'Tomato and Cheese Pastry', 'Puff pastry topped with tomatoes and melted cheddar', 7),
  (17, 'Bacon and Cheese Scone', 'Savoury scone containing smoked bacon and mature cheddar', 6),
  (18, 'Fruit Loaf', 'Traditional sweet bread loaf containing raisins and cinnamon', 5);
INSERT INTO `product_ingredient` (`ingredient_id`, `product_id`, `quantity`)
VALUES
  (5, 1, 50),
  (6, 1, 30),
  (4, 1, 100),
  (7, 2, 80),
  (4, 2, 90),
  (8, 2, 15),
  (1, 3, 100),
  (3, 3, 25),
  (6, 3, 50),
  (25, 3, 30),
  (8, 3, 15),
  (4, 4, 100),
  (22, 4, 40),
  (23, 4, 35),
  (4, 5, 100),
  (17, 5, 60),
  (10, 5, 15),
  (18, 5, 2),
  (2, 6, 90),
  (3, 6, 25),
  (14, 6, 25),
  (12, 6, 3),
  (2, 7, 100),
  (3, 7, 30),
  (10, 7, 25),
  (18, 7, 5),
  (12, 7, 3),
  (9, 7, 30),
  (1, 8, 35),
  (3, 8, 30),
  (10, 8, 35),
  (14, 8, 40),
  (15, 8, 15),
  (8, 8, 20),
  (1, 9, 40),
  (3, 9, 25),
  (10, 9, 35),
  (8, 9, 25),
  (9, 9, 20),
  (16, 9, 2),
  (11, 9, 30),
  (1, 10, 50),
  (3, 10, 30),
  (10, 10, 40),
  (8, 10, 25),
  (21, 10, 15),
  (11, 10, 20),
  (4, 11, 90),
  (19, 11, 25),
  (20, 11, 30),
  (10, 11, 15),
  (8, 11, 10),
  (1, 12, 100),
  (3, 12, 25),
  (6, 12, 40),
  (9, 12, 35),
  (13, 12, 2),
  (8, 12, 15),
  (2, 13, 100),
  (3, 13, 30),
  (9, 13, 35),
  (12, 13, 3),
  (8, 13, 15),
  (1, 14, 45),
  (3, 14, 20),
  (10, 14, 30),
  (8, 14, 25),
  (17, 14, 35),
  (18, 14, 3),
  (9, 14, 20),
  (1, 15, 45),
  (3, 15, 25),
  (10, 15, 30),
  (8, 15, 15),
  (14, 15, 25),
  (16, 15, 1),
  (4, 16, 100),
  (24, 16, 40),
  (6, 16, 35),
  (1, 17, 90),
  (3, 17, 25),
  (5, 17, 35),
  (6, 17, 35),
  (9, 17, 30),
  (13, 17, 2),
  (2, 18, 100),
  (3, 18, 20),
  (10, 18, 25),
  (19, 18, 35),
  (18, 18, 3),
  (12, 18, 3),
  (9, 18, 30);

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;