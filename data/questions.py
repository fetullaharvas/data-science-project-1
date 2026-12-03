import os

import psycopg2

# Use the local PostgreSQL password when provided, with the CI default as fallback.
password = os.environ.get('PGPASSWORD', 'postgres')

def connect_db():
    conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="postgres",
    user="postgres",
    password=password)
    return conn


def question_1_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT customer_name, country FROM customers ORDER BY customer_id')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_2_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM orders ORDER BY total_amount DESC NULLS LAST, order_id LIMIT 5')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_3_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT product_name, price FROM products ORDER BY price, product_id LIMIT 3')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_4_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM customers ORDER BY signup_date, customer_id LIMIT 10')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_5_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT product_name, stock_quantity FROM products ORDER BY stock_quantity DESC NULLS LAST, product_id LIMIT 1')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_6_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM orders ORDER BY order_date DESC NULLS LAST, order_id DESC LIMIT 1')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_7_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT product_name FROM products ORDER BY product_name')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_8_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT customer_id, email FROM customers ORDER BY customer_id LIMIT 5')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_9_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT order_id, total_amount FROM orders ORDER BY total_amount, order_id LIMIT 3')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_10_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM customers WHERE country = 'Turkey' ORDER BY customer_name, customer_id")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data

   