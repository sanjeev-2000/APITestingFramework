import pytest
from utils.api_helper import APIHelper


@pytest.fixture(scope="session")
def api_client():

    client = APIHelper()

    yield client

    client.close()