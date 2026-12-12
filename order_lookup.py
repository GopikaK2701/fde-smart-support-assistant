
import requests


def get_order(order_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{order_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        order = response.json()

        print("\nOrder Information")
        print("-----------------------")
        print("Order ID:", order["id"])
        print("Customer ID:", order["userId"])
        print("Description:", order["title"])

    except requests.exceptions.HTTPError:
        print("Order not found.")

    except requests.exceptions.RequestException as error:
        print("Unable to retrieve order:", error)


def main():

    print("SMART ORDER LOOKUP")
    print("-----------------------")

    order_id = input("Enter order ID (1-100): ")

    if order_id.isdigit():
        if 1<= int(order_id) <= 100:
            get_order(order_id)
        else:
           print("Please enter a valid numeric order ID.")
            
    else:
        print("Please enter a valid numeric order ID.")


if __name__ == "__main__":
    main()
