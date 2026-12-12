
import sqlite3

# Connect to database
connection = sqlite3.connect("support.db")

# Create cursor
cursor = connection.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT,
    email TEXT
)
""")

# Insert customer records
cursor.execute("""
INSERT OR IGNORE INTO customers
(customer_id, name, city, email)
VALUES
(101, 'Anu', 'Mumbai', 'anu@example.com')
""")

cursor.execute("""
INSERT OR IGNORE INTO customers
(customer_id, name, city, email)
VALUES
(102, 'Rahul', 'Pune', 'rahul@example.com')
""")

cursor.execute("""
INSERT OR IGNORE INTO customers
(customer_id, name, city, email)
VALUES
(103, 'Priya', 'Kochi', 'priya@example.com')
""")
cursor.execute(
    "UPDATE customers SET city = ? WHERE customer_id = ?",
    ("Mumbai", 102)
)
# Delete a customer record

cursor.execute(
    "DELETE FROM customers WHERE customer_id = ?",
    (103,)
)

connection.commit()

print("Customer record deleted successfully!")
connection.commit()

print("Customer records inserted successfully!")

cursor.execute("SELECT * FROM customers")

customers = cursor.fetchall()

print("\nCustomer Records:")

for customer in customers:
    print(customer)

# cursor.execute("SELECT * FROM customers WHERE customer_id = ?", (102,))

# customer = cursor.fetchone()
# print(customer)


# Close connection
connection.close()
