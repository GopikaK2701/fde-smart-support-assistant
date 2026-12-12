import sqlite3
from customer_lookup import get_customer


def test_existing_customer(capsys):
    get_customer(101)

    output = capsys.readouterr().out

    assert "Customer Found!" in output
    assert "Anu" in output


def test_missing_customer(capsys):
    get_customer(999)

    output = capsys.readouterr().out

    assert "Customer not found." in output