import json

import azure.functions as func

from function_app import health


def test_health_returns_ok_response():
    request = func.HttpRequest(
        method="GET",
        url="/api/health",
        body=None,
    )

    response = health(request)

    assert response.status_code == 200
    assert response.mimetype == "application/json"

    body = json.loads(response.get_body())

    assert body["status"] == "ok"
    assert body["message"] == "Hello from the Rumplestiltskin API"