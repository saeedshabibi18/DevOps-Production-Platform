from flask import Flask, jsonify
from flask_cors import CORS
import psycopg2
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Database connection
def get_db_connection():
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        database=os.getenv('DB_NAME', 'productsdb'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres'),
        port=os.getenv('DB_PORT', '5432')
    )
    return conn

# Health check endpoint
@app.route('/health')
def health():
    logger.info("Health check requested")
    return jsonify({
        "status": "healthy",
        "service": "product-api",
        "version": "1.0.0"
    }), 200

# Get all products
@app.route('/products')
def get_products():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM products;')
        products = cur.fetchall()
        cur.close()
        conn.close()

        product_list = []
        for product in products:
            product_list.append({
                'id': product[0],
                'name': product[1],
                'price': float(product[2]),
                'category': product[3],
                'stock': product[4]
            })

        logger.info(f"Fetched {len(product_list)} products")
        return jsonify({
            "status": "success",
            "count": len(product_list),
            "products": product_list
        }), 200

    except Exception as e:
        logger.error(f"Database error: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# Get single product
@app.route('/products/<int:product_id>')
def get_product(product_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM products WHERE id = %s;', (product_id,))
        product = cur.fetchone()
        cur.close()
        conn.close()

        if product is None:
            return jsonify({
                "status": "error",
                "message": "Product not found"
            }), 404

        return jsonify({
            "status": "success",
            "product": {
                'id': product[0],
                'name': product[1],
                'price': float(product[2]),
                'category': product[3],
                'stock': product[4]
            }
        }), 200

    except Exception as e:
        logger.error(f"Database error: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# API info endpoint
@app.route('/')
def index():
    return jsonify({
        "service": "Product API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "products": "/products",
            "single_product": "/products/<id>"
        }
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
