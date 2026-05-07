import pytest
from utils.csv_reader import read_csv


test_data_valid = read_csv("test_data/payload_valid.csv")


def test_verifyValidInput(api_client):

    payload = {
    "loan_amount": 20000,
    "income": 150000,
    "credit_score": 820,
    "age": "40"
    }

    response = api_client.post(
        "/predict",
        payload
    )

    keySet_response = response.json().keys()

    assert response.status == 200

    assert "prediction" in keySet_response and "probability" in keySet_response



@pytest.mark.parametrize("data", test_data_valid)
def test_verifyValidResponseData(api_client, data):

    payload = {
        "loan_amount": int(data["loan_amount"]),
        "income": int(data["income"]),
        "credit_score": int(data["credit_score"]),
        "age": int(data["age"])
    }


    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 200

    response = response.json()

    assert response["prediction"] == "No Default" or response["prediction"] == "Default"

    assert response["probability"] > 0 and response["probability"] < 1
    
def test_verifyInvalidHttpMethods(api_client):

    payload = {
        "loan_amount": 20000,
        "income": 150000,
        "credit_score": 820,
        "age": "40"
    }

    response = api_client.get(
        "/predict"
    )

    assert response.status == 405

    response = api_client.put(
        "/predict",
        payload
    )

    assert response.status == 405

    response = api_client.delete(
        "/predict"
    )

    assert response.status == 405

def test_VerifyInvalidEndpoint(api_client):

    payload = {
        "loan_amount": 20000,
        "income": 150000,
        "credit_score": 820,
        "age": "40"
    }

    response = api_client.post(
        "/predict123",
        payload
    )

    assert response.status == 404

