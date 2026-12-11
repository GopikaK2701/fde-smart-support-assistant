
from main import find_answer


def test_refund():
    result = find_answer("I need a refund")
    assert "30 days" in result


def test_delivery():
    result = find_answer("How long is delivery?")
    assert "3 to 5 business days" in result


def test_cancellation():
    result = find_answer("I want to cancel my order")
    assert "before it is shipped" in result


def test_business_hours():
    result = find_answer("What are your business hours?")
    assert "9 AM to 6 PM" in result


print("Running automated tests...")

test_refund()
test_delivery()
test_cancellation()
test_business_hours()

print("All tests passed!")
