
# Smart Support Assistant
# Version 1.0

knowledge_base = {
    "refund": "Customers can request a refund within 30 days of purchase.",
    "delivery": "Standard delivery takes 3 to 5 business days.",
    "payment": "We accept credit cards, debit cards and UPI.",
    "account": "Customers can reset their password using the Forgot Password option.",
    "support": "Our customer support team is available Monday to Friday.",
    "cancel": "Customers can cancel an order before it is shipped.",
    "business hours": "Our business hours are Monday to Friday, 9 AM to 6 PM."
}


def find_answer(question):
    question = question.lower()

    for keyword, answer in knowledge_base.items():
        if keyword in question:
            return answer

    return "Sorry, I couldn't find an answer. Please contact our support team."


def main():
    print("================================")
    print("   SMART SUPPORT ASSISTANT")
    print("================================")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Customer: ")

        if question.lower() == "exit":
            print("Assistant: Thank you for contacting us!")
            break

        answer = find_answer(question)
        print("Assistant:", answer)
        print()


if __name__ == "__main__":
    main()
