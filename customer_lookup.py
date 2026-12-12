import sqlite3

def get_customer(customer_id):

    try:
        with sqlite3.connect("support.db") as connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM customers WHERE customer_id = ?",
                (customer_id,)
            )

            customer = cursor.fetchone()

        if customer:
            print("\nCustomer Found!")
            print("ID:", customer[0])
            print("Name:", customer[1])
            print("City:", customer[2])
            print("Email:", customer[3])
        else:
            print("Customer not found.")

    except sqlite3.Error as error:
        print("Database error:", error)


def main():
    print("SMART CUSTOMER LOOKUP")
    print("----------------------")

    customer_id = input("Enter Customer ID: ")

    if customer_id.isdigit():
        get_customer(int(customer_id))
    else:
        print("Please enter a valid customer ID.")


if __name__ == "__main__":
    main()