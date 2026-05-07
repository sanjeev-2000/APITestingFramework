import pytest
from utils.csv_reader import read_csv


test_data_invalid = read_csv("test_data/payload_invalid.csv")


def test_verifyMissingAge(api_client):

    payload = {
        "loan_amount": 20000,
        "income": 150000,
        "credit_score": 820,
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    for error in errors:

        if (error["type"] == "missing"and error["loc"][-1] == "age"):
            error_found = True
            break

    assert error_found, (
        "Missing validation for age not found"
    )

def test_verifyMissingLoanAmount(api_client):

    payload = {
        "income": 150000,
        "credit_score": 820,
        "age": 22
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    for error in errors:

        if (error["type"] == "missing" and error["loc"][-1] == "loan_amount"):
            error_found = True
            break

    assert error_found, (
        "Missing validation for loan_amount not found"
    )

def test_verifyMissingCreditScore(api_client):

    payload = {
        "loan_amount": 20000,
        "income": 150000,
        "age" : 22
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    for error in errors:

        if (error["type"] == "missing"and error["loc"][-1] == "credit_score"):
            error_found = True
            break

    assert error_found, (
        "Missing validation for credit score not found"
    )

def test_verifyMissingIncome(api_client):

    payload = {
        "loan_amount": 20000,
        "credit_score": 820,
        "age" : 22
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    for error in errors:

        if (error["type"] == "missing"and error["loc"][-1] == "income"):
            error_found = True
            break

    assert error_found, (
        "Missing validation for income not found"
    )

def test_verifyAllFieldsMissing(api_client):

    payload = {
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    count = 0

    for error in errors:

        if (error["type"] == "missing" and error["loc"][-1] in ["income","age","loan_amount","credit_score"]):
            count += 1

    if count == 4:
        error_found = True

    assert error_found, (
        "Missing validation for all parameters"
    )

@pytest.mark.parametrize("data", test_data_invalid)
def test_verifyInvalidPayload(api_client, data):

    payload = {
        "loan_amount": data["loan_amount"],
        "income": data["income"],
        "credit_score": data["credit_score"],
        "age": data["age"]
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 422

    error_found = False

    response = response.json()

    errors = response["detail"]

    for error in errors:

        if (error["type"] == data["type"] and error["msg"] == data["msg"]):
            error_found = True
            break

    assert error_found, (
        "Incorrect Validation in place"
    )
