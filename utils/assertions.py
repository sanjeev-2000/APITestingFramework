def verify_status_code(response, expected_code):

    assert response.status == expected_code


def verify_response_contains(response_body, key):

    assert key in response_body