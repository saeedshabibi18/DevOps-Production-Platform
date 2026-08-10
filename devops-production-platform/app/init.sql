-- Create products table
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    stock INTEGER NOT NULL
);

-- Insert sample data
INSERT INTO products (name, price, category, stock) VALUES
    ('Laptop Pro 15', 999.99, 'Electronics', 50),
    ('Wireless Mouse', 29.99, 'Electronics', 200),
    ('Mechanical Keyboard', 79.99, 'Electronics', 150),
    ('USB-C Hub', 49.99, 'Electronics', 100),
    ('Monitor 27inch', 399.99, 'Electronics', 30),
    ('Standing Desk', 299.99, 'Furniture', 20),
    ('Ergonomic Chair', 249.99, 'Furniture', 15),
    ('Webcam HD', 89.99, 'Electronics', 75),
    ('Headphones Pro', 199.99, 'Electronics', 60),
    ('Desk Lamp LED', 39.99, 'Furniture', 120);
