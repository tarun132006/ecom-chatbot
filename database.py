import sqlite3

def init_db():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    
    cursor.execute("DROP TABLE IF EXISTS products")
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            description TEXT,
            image_url TEXT,
            in_stock BOOLEAN DEFAULT 1
        )
    ''')

    cursor.executemany('''
        INSERT INTO products (name, category, price, description, image_url, in_stock)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', [
        ("Samsung Galaxy S24", "Electronics", 79999, "Latest Samsung flagship phone with AI features", "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400", 1),
        ("Apple iPhone 15", "Electronics", 89999, "Apple iPhone with Dynamic Island", "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=400", 1),
        ("Sony WH-1000XM5", "Electronics", 29999, "Premium noise cancelling headphones", "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=400", 1),
        ("Nike Air Max", "Footwear", 8999, "Comfortable running shoes", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400", 1),
        ("Levi's 511 Jeans", "Clothing", 3999, "Slim fit jeans for men", "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400", 1),
        ("Wooden Study Table", "Furniture", 12999, "Spacious study table with drawers", "https://images.unsplash.com/photo-1518455027359-f3f8164ba6bd?w=400", 1),
        ("Instant Pot", "Kitchen", 6999, "7-in-1 electric pressure cooker", "https://images.unsplash.com/photo-1585515320310-259814833e62?w=400", 1),
        ("Yoga Mat", "Sports", 1299, "Non-slip exercise yoga mat", "https://images.unsplash.com/photo-1601925228008-56951b677a28?w=400", 1),
    ])

    conn.commit()
    conn.close()

def get_all_products():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, category, price, description, image_url, in_stock FROM products")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_products_as_text():
    products = get_all_products()
    text = "Available products in our store:\n\n"
    for p in products:
        id, name, category, price, description, image_url, in_stock = p
        stock = "In Stock" if in_stock else "Out of Stock"
        text += f"- {name} ({category}): ₹{price:,.0f} — {description} [{stock}]\n"
    return text