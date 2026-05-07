import pytest
from utils.csv_reader import read_csv

def test_verifyDefaultClassification(api_client):

    payload = {
        "loan_amount": 500000,
        "income": 18000,
        "credit_score": 390,
        "age": 20
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 200

    response = response.json()

    assert response["prediction"] == "Default" and response["probability"] > 0 and response["probability"] < 1

def test_verifyNoDefaultClassification(api_client):

    payload = {
        "loan_amount": 18000,
        "income": 500000,
        "credit_score": 390,
        "age": 20
    }

    response = api_client.post(
        "/predict",
        payload
    )

    assert response.status == 200

    response = response.json()

    assert response["prediction"] == "No Default" and response["probability"] > 0 and response["probability"] < 1

def test_DuplicatePayloadPredictions(api_client):

    payload = {
        "loan_amount": 18000,
        "income": 500000,
        "credit_score": 390,
        "age": 20
    }

    response1 = api_client.post(
        "/predict",
        payload
    )

    response2 = api_client.post(
        "/predict",
        payload
    )

    assert response1.status == 200 and response2.status == 200

    response1 = response1.json()
    response2 = response2.json()

    assert response1["prediction"] == response2["prediction"] and response1["probability"] == response2["probability"]